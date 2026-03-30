# -*- coding: utf-8 -*-
{
    'name': "Agentic Payment Protocol 2 (AP2) Connector",
    'summary': "Enable Zero-Click AI payments via cryptographic AP2 JWT Mandates",
    'description': """
Universal Commerce Protocol - AP2 Payment Provider
==================================================
This module extends the Odoo Payment Provider system to support Google's Agentic Payment Protocol 2 (AP2). 
It authenticates checkout sessions initiated by AI Agents using JSON Web Token (JWT) signatures, 
verifying that the agent is authorized to complete the transaction on behalf of the user.

Key Features:
- Native `payment.provider` for AP2.
- Cryptographic JWT validation (requires `PyJWT`).
- Seamless integration with `ucp_connector`.
    """,
    'author': "TMFCoders SL",
    'website': "https://tmfcoders.com",
    'category': 'Sales/Sales',
    'images': ['static/description/main_screenshot.png'],
    'version': '19.0.1.0.0',
    'price': 49.00,
    'currency': 'EUR',
    'license': 'OPL-1',
    'depends': ['payment', 'sale'],
    'external_dependencies': {
        'python': ['PyJWT', 'cryptography'],
    },
    'data': [
        'security/ir.model.access.csv',
        'views/payment_provider_views.xml',
        'data/payment_provider_data.xml',
    ],
    'installable': True,
    'application': False,
}
