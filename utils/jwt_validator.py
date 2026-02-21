import jwt
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey
import logging

_logger = logging.getLogger(__name__)

class AP2Validator:
    """
    Validates Google Agentic Payment Protocol 2 (AP2) JSON Web Tokens.
    """
    
    @staticmethod
    def verify_mandate(jwt_token, public_key_pem, expected_audience="odoo_ucp_merchant_123"):
        """
        Verifies the cryptographic signature of an AP2 Mandate.
        Returns the decoded payload if valid, raises ValueError if invalid.
        """
        try:
            # In production, Odoo would dynamically fetch Google's rolling AP2 Public JWKS
            # For this MVP, we assume a statically configured PEM or a mock validation.
            decoded_payload = jwt.decode(
                jwt_token,
                public_key_pem,
                algorithms=["RS256"],
                audience=expected_audience,
                options={"verify_exp": True} # Always verify expiration in financial transactions
            )
            
            _logger.info("AP2 Mandate successfully verified: %s", decoded_payload.get('jti', 'Unknown ID'))
            return decoded_payload
            
        except jwt.ExpiredSignatureError:
            _logger.error("AP2 Mandate Token has expired.")
            raise ValueError("AP2 Mandate Token has expired.")
        except jwt.InvalidTokenError as e:
            _logger.error("Invalid AP2 Mandate Token: %s", str(e))
            raise ValueError(f"Invalid AP2 Mandate Token: {str(e)}")
