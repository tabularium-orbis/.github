# Next steps for Choros in Rust and Python

**Goal:** keep Rust and Python ports in parity with Go catalogs, benchmarks, and automated data refreshes.

**Decisions locked on 2026-12-28**
- **Coordinates:** fixed in `choros` (Go) before `0.1.0` via CLDR `primaryZones.json` + documented 5-country multi-zone supplements (`AU`, `BR`, `CA`, `FM`, `RU`), omitting zero coordinates for uninhabited `BV`/`HM` in `countries.json` (`Option<Coordinates>` / `Coordinates | None` stays `None`).
- **Versioning:** CalVer (`v1.YYYYMMDD.N`) in Go; SemVer (`0.1.0`, `0.2.0`, ...) + `DATA_VERSION` in Rust and Python.
- **Package names:** `choros` on both crates.io and PyPI.
- **Cross-language benchmarks:** `internal/crossbench.py` and `docs/cross-language-performance.md` in `choros` (unit-tested in Go CI; full 3-way runs at milestones).

**Status**
- **Phase 1 (done):** `choros-rs` `#7`–`#10` and `choros-py` `#5`–`#9` are merged on `main`.
- **Phase 1b (done):** `choros` `v1.20261229.0` published with CLDR `primaryZones` coordinates, omitted zero coordinates for `BV`/`HM`, and `internal/crossbench.py`.
- **Phase 2 (done):** `choros 0.1.0` published on both [crates.io](https://crates.io/crates/choros) and [PyPI](https://pypi.org/project/choros/) with OIDC trusted publishing, static zero-alloc lookup indexes in Rust, `mypy --strict` + Windows CI in both ports, and refreshed `0.1.0` cross-language benchmark numbers.
- **Phase 3 (done):** `choros 0.2.0` published on both [crates.io](https://crates.io/crates/choros) and [PyPI](https://pypi.org/project/choros/) via OIDC with offline `holidays` calendars across 47 countries and 113 subdivisions (all 2,996 conformance cases passing), Phase 2 `--suite holidays` benchmarks in `choros/docs/cross-language-performance.md`, and weekly + manual `update-data.yml` PR automation in both repos.

**Remaining polish**
- Export updated Rust and Python cards/social previews from `brand/tabularium-orbis-brand.fig` and re-upload the two GitHub social previews.

**Next (Phase 4):** localized names, time zones, phone, address.
