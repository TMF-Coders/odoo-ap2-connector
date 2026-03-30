import jwt
import datetime
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from odoo.tests.common import TransactionCase
from ..utils.jwt_validator import AP2Validator

class TestAp2Mandate(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super(TestAp2Mandate, cls).setUpClass()
        # Generate a mock RSA keypair for testing
        cls.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        cls.public_key = cls.private_key.public_key()
        
        cls.private_pem = cls.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        cls.public_pem = cls.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        cls.provider = cls.env['payment.provider'].create({
            'name': 'AP2 Test Provider',
            'code': 'ap2',
            'state': 'test',
            'ap2_merchant_id': 'test_merchant_123',
            'ap2_public_key': cls.public_pem.decode('utf-8')
        })

    def _generate_valid_jwt(self, payload):
        return jwt.encode(payload, self.private_pem, algorithm="RS256")

    def test_01_valid_mandate(self):
        """ Test a cryptographically sound mandate signed by our private key is parsed """
        payload = {
            "aud": "test_merchant_123", # Audience must match
            "authorized_amount": 50.00,
            "currency": "EUR",
            "jti": "mandate_abc_123",
            "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15)
        }
        token = self._generate_valid_jwt(payload)
        
        decoded = AP2Validator.verify_mandate(token, self.public_pem, "test_merchant_123")
        self.assertEqual(decoded['jti'], "mandate_abc_123")

    def test_02_invalid_audience(self):
        """ Prevent attacks where a token is issued for a different vendor """
        payload = {
            "aud": "wrong_merchant",
            "authorized_amount": 50.00,
            "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15)
        }
        token = self._generate_valid_jwt(payload)
        
        with self.assertRaises(ValueError):
            AP2Validator.verify_mandate(token, self.public_pem, "test_merchant_123")

    def test_03_expired_token(self):
        """ Expired mandates should be utterly rejected """
        payload = {
            "aud": "test_merchant_123",
            "authorized_amount": 50.00,
            "exp": datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=1) # Past
        }
        token = self._generate_valid_jwt(payload)
        
        with self.assertRaises(ValueError):
            AP2Validator.verify_mandate(token, self.public_pem, "test_merchant_123")
