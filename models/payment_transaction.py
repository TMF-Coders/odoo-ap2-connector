import logging
from odoo import models, fields, _
from odoo.exceptions import ValidationError
from ..utils.jwt_validator import AP2Validator

_logger = logging.getLogger(__name__)

class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    ap2_mandate_id = fields.Char(string="AP2 JWT Mandate ID", readonly=True)

    def _get_specific_processing_values(self, processing_values):
        """ Override to provide AP2 specific processing values. """
        res = super()._get_specific_processing_values(processing_values)
        if self.provider_code != 'ap2':
            return res
        # No redirection needed for Zero-Click, the flow is purely S2S
        return res

    def _process_notification_data(self, notification_data):
        """
        Process the AP2 payment notification.
        Here notification_data is expected to contain the 'jwt_mandate'.
        """
        super()._process_notification_data(notification_data)
        if self.provider_code != 'ap2':
            return

        jwt_token = notification_data.get('jwt_mandate')
        if not jwt_token:
            raise ValidationError(_("Missing AP2 JWT Mandate in payment data."))

        try:
            # 1. Cryptographic Validation
            public_key = self.provider_id.ap2_public_key
            audience = self.provider_id.ap2_merchant_id
            
            payload = AP2Validator.verify_mandate(jwt_token, public_key, audience)
            
            # 2. Price Gouging / Intention verification
            # Ensure the AI Agent authorized the EXACT same amount the cart reflects
            authorized_amount = float(payload.get('authorized_amount', 0.0))
            if abs(self.amount - authorized_amount) > 0.01:
                _logger.warning("AP2 Amount Mismatch: Authorized %s != Cart %s", authorized_amount, self.amount)
                self._set_error(_("Amount mismatch. Agent authorized %s but cart is %s", authorized_amount, self.amount))
                return

            # 3. Success
            self.ap2_mandate_id = payload.get('jti', '')
            self._set_done()
            
        except ValueError as e:
            self._set_error(str(e))
