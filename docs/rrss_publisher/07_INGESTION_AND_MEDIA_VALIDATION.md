# 07 — Ingestion, media validation and asset custody

## V1 local import

The agent must implement explicit CLI import before any watcher or producer integration:

```powershell
rrss-publisher ingest `
  --video "D:\approved-deliveries\asset.mp4" `
  --manifest "D:\approved-deliveries\asset.video-ready.json"
```

The operator passes a path; the JSON manifest does not contain local path strings. Import is a copy, not a move. Source file is read-only and rehashed after copy. Publisher storage is outside the project checkout, e.g. `%LOCALAPPDATA%\RRSSPublisher\objects\sha256\...` for local development.

## Reject paths / material classes

Reject any import under or matching project paths such as `artifacts/tests`, `artifacts/qa`, `artifacts/evidence`, `artifacts/work`, `artifacts/scratch`, `artifacts/prototypes`, G4 review roots, temporary Godot/FFmpeg directories, and any filename/path declaring `REVIEW`, `TEST_ONLY`, `SAMPLE`, `PREVIEW`, `DRAFT` or `TEMP` unless an explicit later policy allows a reviewed preview. Do not rely on filename alone; verify release receipt and profile metadata.

`REVIEW_720` is explicitly non-publishable. G4 PNGs are not videos. A successful G4 receipt is not a release receipt.

## File checks

1. Resolve the file path; reject symlink/junction escapes and network paths unless explicitly configured for the import CLI.
2. Ensure regular file; reject empty, too large (configured max), unsupported extension/MIME mismatch.
3. Copy to quarantine with generated random staging name; do not trust original name for storage path.
4. Compute SHA-256 while copying; compare to the manifest's `media.sha256` and size.
5. Determine MIME from magic bytes/container parser; do not trust extension.
6. Probe video/audio streams with a configured, independently pinned `ffprobe` binary if present. Do not use or alter the generator's pinned media toolchain. If no approved probe binary is configured, keep media status `NEEDS_PROBE` and block publication.
7. Validate duration, frame rate, width/height, codec/container and audio presence against an allowlist profile.
8. Check rights, territorial scope, expiry, platform compatibility and AI/disclosure metadata.
9. Move the verified copy atomically to the publisher's content-addressed store; record receipt and immutable hash.

## Remote storage / future event ingress

Prefer object version identifiers and allowlisted buckets. If URL pull is ever supported:
- HTTPS only; exact host allowlist; no localhost/private/link-local/multicast/metadata-service IPs;
- resolve and validate DNS addresses at connection time; revalidate redirects; disable redirects by default;
- strict request size, read timeout and total deadline;
- fetch only a specific object version;
- verify bytes/hash independently;
- no user-supplied arbitrary URL. Never follow a signed URL from the manifest without verifying issuer and scope.

## Derivatives

The source master is immutable. A platform-specific transcode/thumbnail is a derived asset with parent hash, tool version/hash, exact argv/profile and output hash. Store all derivatives in publisher-owned storage, never generator outputs. Do not add transcoding until a real adapter's media requirements make it necessary.

## Retention

Retention duration is an operator decision. Do not delete the only copy while a publication is processing, unknown, disputed or required for audit. Deletion workflow must first reconcile remote state and preserve non-media audit evidence.
