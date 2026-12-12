# Post-quantum cryptography (PQC) notes

Documentation-only note from the Ban-Enterprises fleet PQC readiness audit. **No algorithm or crypto implementation changes in this PR.**

## Allowlist

Allowed public-key algorithms for new work in this fleet:

- NIST **P-384**
- **RSA-3072**
- **ML-KEM\***
- **ML-DSA\***

Do **not** hand-roll cryptography. Prefer library and platform config upgrades.

## Audit findings (this repository)

No public-key cryptography findings in the audit pass (status: `brief-no-pk`).

Notes: Skills/docs content; no PK crypto APIs.

**Allowed algorithms present in-repo:** none observed (P-384 / RSA-3072 / ML-KEM / ML-DSA).

Evidence: project store `internal/pqc/repos/Ban-Enterprises__aios-skills.md`; fleet report `docs/pqc-readiness-audit.md`.

## Next steps

1. **Hybrid TLS** — Enable TLS 1.3 hybrid KEX (**X25519MLKEM768**) on the hosting edge / reverse proxy when the platform supports it; document gaps if not.
2. **Hybrid SSH** — If/when SSH deploy is used, prefer OpenSSH **mlkem768x25519-sha256**; interim allowlisted stopgaps only: P-384 or RSA-3072.
3. **ML-DSA** — Plan **ML-DSA** (or hybrid) for certificates, artifact signing, and app signatures when CAs/vendors support it.

This file is intentionally short. Migration code changes wait on explicit go-ahead and must not invent crypto.
