# Security Policy

## Scope

Tabularium Orbis libraries (`choros`, `choros-rs`, `choros-py`) are zero-dependency, read-only offline libraries backed by compile-time generated static datasets (no runtime network calls, no runtime file I/O).

## Reporting a Vulnerability

If you discover a security issue (for example, a panic/DoS in a parser or unmarshaler, a supply-chain issue in a data generator or release workflow, or a checksum verification bypass), please report it privately via the affected repository's GitHub Security Advisories instead of opening a public issue:

- `choros` (Go): <https://github.com/tabularium-orbis/choros/security/advisories/new>
- `choros-rs` (Rust): <https://github.com/tabularium-orbis/choros-rs/security/advisories/new>
- `choros-py` (Python): <https://github.com/tabularium-orbis/choros-py/security/advisories/new>

We aim to acknowledge reports within 72 hours and coordinate a fix and release promptly.
