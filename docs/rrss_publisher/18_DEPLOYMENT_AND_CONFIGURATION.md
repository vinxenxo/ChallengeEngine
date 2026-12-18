# 18 — Deployment and configuration

## Local Windows development

- Use the independent venv under `services/rrss_publisher/.venv` or an external venv. Do not reuse the generator environment implicitly.
- Local runtime root: `%LOCALAPPDATA%\RRSSPublisher\` (database, media objects, temp uploads, logs). Do not use `artifacts/`.
- Start API on `127.0.0.1` by default; separate worker command.
- SQLite only for local single-process development/test. Use a separate test DB per test run.
- No platform credentials required for fake adapter test.

## Production deployment target

- Independent Linux container/service deployment, separate from ChallengeEngine.
- PostgreSQL with backups and tested restore.
- S3-compatible object storage with versioning/encryption/lifecycle policy.
- Separate API and worker processes; scheduler may be worker role.
- Secret manager/KMS for OAuth and encryption keys.
- TLS termination, domain/redirect allowlists, outbound egress control, observability and alerting.
- No deployment coupling to generator release or health checks.

## Configuration keys (names may be refined but semantics fixed)

```dotenv
RRSS_ENV=development
RRSS_BIND_HOST=127.0.0.1
RRSS_BIND_PORT=8787
RRSS_DATABASE_URL=sqlite:///...       # local only
RRSS_STORAGE_BACKEND=local
RRSS_STORAGE_ROOT=...                 # outside repository
RRSS_MAX_UPLOAD_BYTES=1073741824
RRSS_FFPROBE_PATH=                    # explicit path and SHA pin required for media inspection
RRSS_LIVE_PUBLISH_ENABLED=false
RRSS_ALLOW_PUBLIC_POSTS=false
RRSS_ENABLE_YOUTUBE=false
RRSS_ENABLE_INSTAGRAM=false
RRSS_ENABLE_FACEBOOK=false
RRSS_ENABLE_TIKTOK_API=false          # must remain false in V1
RRSS_ADMIN_AUTH_ENABLED=true
RRSS_SECRET_KEY_REF=                  # OS credential store/KMS reference; not secret value
```

Do not place actual credentials or tokens in `.env.example`. Real provider flags remain false until a manual account test is approved. Public posting requires a second explicit gate even after the platform flag is enabled.

## Startup/readiness

`health/live` means the process is alive. `health/ready` requires configuration parse, DB connectivity, storage read/write probe and encryption capability. It does not mean platform credentials are valid. Account credential health is a separate status.

## Backup / restore

Back up DB and object-store versions together with encryption key references. Test restore to isolated environment. Never restore production OAuth tokens into a developer machine.
