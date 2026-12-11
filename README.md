<div align="center">
<img src="docs/banner.svg" alt="SENTINEL project banner" width="100%" />

![Python](https://img.shields.io/badge/Python-0e7490?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-0e7490?style=for-the-badge) ![Ollama](https://img.shields.io/badge/Ollama-0e7490?style=for-the-badge) ![AIOps](https://img.shields.io/badge/AIOps-0e7490?style=for-the-badge)

**SENTINEL | Reproducible engineering portfolio**

[Quick start](#quick-start) · [Architecture](#architecture) · [Operations](docs/operations.md) · [License](LICENSE)
</div>

---

## Overview
A local incident controller with optional LLM summaries, deterministic remediation policy, health verification and JSON-lines audit history. Unknown incidents require review. The model never selects commands.

## Architecture
```mermaid
flowchart LR
  Probe --> Alert --> Policy --> Runbook --> Verify --> Audit
  Alert --> LLM --> Audit
```
## Quick start
```bash
python sentinel.py events/service-down.json
docker compose up -d
python watch.py --execute
```
In another terminal run `docker compose stop demo` to simulate an outage. Optional: install Ollama, pull `llama3.2`, and add `--ai` to the watcher. No model is required for deterministic recovery.

## Automation scope
| Incident | Response |
|---|---|
| Demo HTTP outage | Restart and verify |
| CPU or disk alert | Review only |
| Unknown event | Review only |


## Verification

```bash
python -m unittest discover -s tests -v
```

See [verification record](docs/verification.md) for actual local results. External infrastructure deployment is not certified by these tests.
