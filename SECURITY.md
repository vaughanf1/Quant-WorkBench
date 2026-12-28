# Deployment security

Quant Workbench is a single-operator research application, not a multi-tenant or public trading service. The Docker Compose port binds to localhost by default. Use an authenticated private ingress for remote access; do not publish the API directly. The API can initiate data jobs and paid model requests.

Built-in strategies work by default. Custom/AI-authored Python execution is **disabled by default**, including previously saved Python. On a private development instance only, a trusted operator may opt in using `ALLOW_TRUSTED_STRATEGY_CODE=true` after reviewing all code. AST checks are not a security sandbox. Do not enable this on public/shared instances; isolate code in a credential-free, resource-limited worker before permitting untrusted strategy submissions. Declarative custom signals remain available.

Keep real credentials in deployment secret storage. Report security issues privately to the repository owner; never post secrets or sensitive data in an issue.
