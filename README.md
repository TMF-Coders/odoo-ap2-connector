# Agentic Payment Protocol 2 (AP2) Connector

Secure, Zero-Click payments for AI Agents in Odoo.

## 🚀 Overview
The **AP2 Connector** implements Google's **Agentic Payment Protocol 2.0**. It allows autonomous AI agents to browse, select, and purchase products on behalf of human users using cryptographic JWT mandates.

## ✨ Key Features
- **Native Odoo Payment Provider**: Integrated directly into the checkout flow.
- **JWT Cryptographic Verification**: Ensures every transaction is signed by a valid, authorized agent.
- **Mandate Controls**: Respects spending limits and expiration dates defined in the user's mandate.
- **UCP Ready**: Designed to work in tandem with the `ucp_connector`.

## 🛠️ Requirements
- `PyJWT`
- `cryptography`

## 📦 Installation
1. Install the Python dependencies: `pip3 install PyJWT cryptography`.
2. Install the module via Odoo Apps.
3. Configure the **AP2 Payment Provider** in **Website > Configuration > Payment Providers**.

## 👨‍💻 Author
**TMFCoders SL**  
[tmfcoders.com](https://tmfcoders.com)  

## 📄 License
Licensed under **OPL-1**.
