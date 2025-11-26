# Security notes and brief threat model

- No secrets stored in repo.
- Validate inputs (done via Pydantic).
- Threats: malicious prompt injection – mitigate by sanitizing outputs and access controls.
