from odoo import fields, models, api

class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(
        selection_add=[('ap2', "Agentic Payment 2 (UCP)")], ondelete={'ap2': 'set default'})
    
    # AP2 specific configuration fields
    ap2_merchant_id = fields.Char(
        string="AP2 Merchant ID",
        help="The Merchant ID registered with Google Universal Commerce.",
        required_if_provider='ap2')
        
    ap2_public_key = fields.Text(
        string="AP2 Public Key (PEM)",
        help="The public key to verify Agent signatures securely.",
        required_if_provider='ap2')

    def _get_supported_currencies(self):
        """ Override to support all currencies since AP2 delegates processing to the Agent's wallet. """
        res = super()._get_supported_currencies()
        if self.code == 'ap2':
            return self.env['res.currency'].search([])
        return res
