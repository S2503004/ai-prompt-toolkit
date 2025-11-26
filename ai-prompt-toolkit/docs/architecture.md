# Architecture

The system is a small HTTP API (FastAPI) exposing a prompt evaluation service.
Components:
- FastAPI: HTTP interface, validation, logging
- Evaluator: local heuristics for scoring prompts
- CLI: quick tool for developers
- Optional: telemetry sink (not implemented in v0.1.0)
