# Open WebUI & LibreChat setup

Drop-in configs to connect self-hosted **Open WebUI** or **LibreChat** to `https://lovelyrouter.com/v1` (one prepaid key for Claude, GPT, Gemini and hosted open-weight models).

## Open WebUI (Docker)

```bash
export LOVELY_API_KEY=lr-...
docker compose up -d
```

Open http://localhost:3000 — every enabled model appears automatically via `/v1/models`.

## LibreChat

Copy `librechat.yaml` into your LibreChat directory and set `LOVELY_API_KEY` in `.env`.
