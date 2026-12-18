# 28 — Local Windows developer runbook

This runbook describes the intended local workflow once M1/M2 code exists. It does not imply the package already contains a runnable service.

## Prerequisites

- Python 3.13 (the project currently uses Python 3.13.14; verify the active runtime).
- PowerShell 5.1 or later for operator scripts; service itself should be platform-neutral Python.
- No provider credentials required for offline mode.
- An MP4 fixture and matching VideoReady manifest under a test-only location, not a Smoke18 evidence artifact.

## Environment

Create a dedicated environment for this service only. Do not reuse the generator or C11C Suite environment.

```powershell
Set-Location 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\services\rrss_publisher'
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

The agent may choose an equivalent pinned environment tool, but dependencies must remain service-local. Do not install RRSS packages into the global Python used for the generator.

## Local data directory

Use `%LOCALAPPDATA%\RRSSPublisher\` for SQLite DB, local object store, temp uploads and logs. It must not be under the project checkout. The service must create it with least-privilege ACLs and refuse a configured path inside the checkout.

## Offline start (after implementation)

```powershell
rrss-publisher doctor
rrss-publisher migrate
uvicorn rrss_publisher.api.app:app --host 127.0.0.1 --port 8787
# separate terminal
rrss-publisher worker --poll-interval 2
```

The exact module/entrypoint may be refined by the agent, but the API and worker remain separate processes.

## First acceptance exercise

- `doctor` returns ready without platform secrets.
- `health/live` responds; `health/ready` reports DB/storage ready.
- Import a synthetic MP4 with `release_eligibility=NOT_APPROVED`; it is blocked.
- Import a synthetic fully-cleared fixture under test database; verify hash and media metadata; draft publication via fake adapter; preview and approve; fake publish; inspect audit trail.
- Set service stop and verify ChallengeEngine still starts/runs unaffected.
- Check no DB, media, token, `.env` or logs were written inside checkout.

## Live accounts

Do not start OAuth or publish until operator supplies platform developer-app configuration and explicitly approves a private/test upload. Keep `RRSS_LIVE_PUBLISH_ENABLED=false`, `RRSS_ALLOW_PUBLIC_POSTS=false`, `RRSS_ENABLE_TIKTOK_API=false` until authorized.
