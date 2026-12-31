# Palo Alto Firewall AI Agent V15
## Secure Agent-to-Agent Communication — Offline Simulation

Three logical roles in one Python process: inventory, policy analysis, and review queue preparation. A fixed route allowlist validates sender, recipient, task and bounded synthetic input. This is not A2A protocol, identity authentication, or network transport.

```text
Synthetic records -> inventory role -> policy role -> review role
                         fixed route       candidate findings
                                                -> human review (external)
```

Run:
```bash
python agents.py
python -m unittest discover -s tests -v
```
No dependencies beyond Python standard library. Checks only broad source on allow rules; no destination analysis or threat verdict. No live firewall, A2A SDK, JSON-RPC, agent cards, TLS, authenticated identities, persistence, LLM, or remediation. Role names are caller-controlled and must not be treated as authorization. Not production-ready. Standalone from V14.
