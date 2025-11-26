# ai-prompt-toolkit

Prompt engineering toolkit: FastAPI backend, CLI, and example prompt evaluator for prompt testing and telemetry.

## System architecture (Mermaid)

```mermaid
flowchart LR
  U[User / CLI / Frontend] -->|HTTP| API[FastAPI Prompt API]
  API --> Evaluator[Local Prompt Evaluator]
  API --> DB[(Optional: telemetry store)]
  Evaluator --> Metrics[(Scoring & token analysis)]
  API --> Logs[(Structured logs)]
```

## Quickstart (local via Docker)

```bash
# build
make build
# start (background)
docker-compose up -d
# run tests
make test
# call example endpoint
curl -s -X POST http://localhost:8000/v1/prompt/eval -H "Content-Type: application/json" -d '{"prompt":"Hello world","metadata":{}}' | jq
```

## Features

- REST API `/v1/prompt/eval` for prompt evaluation (JSON).
- CLI: `tools/cli_eval.py` for quick prompt scoring.
- Example prompts in `examples/data/`.
- Tests with `pytest` and coverage via `make test`.

## Files & structure

See top-level tree in repository.

## API (summary)

- `POST /v1/prompt/eval` -> { "score": float, "tokens": int, "meta": {...} }

Full API docs: `docs/api.md` (OpenAPI included).

## Troubleshooting

- If Docker build fails, ensure Docker daemon is running and you have network access to install dependencies.
- Check `.env.example` for environment variables.

## License

MIT (see LICENSE)

