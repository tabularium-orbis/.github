# Next steps for Choros in Rust and Python

**Goal:** publish `0.1.0` of both libraries on crates.io and PyPI, then add holidays in `0.2.0`.

**Decisions locked on 2026-12-28**
- **Coordinates:** fixed in `choros` (Go) before `0.1.0` via CLDR `primaryZones.json` + documented 5-country multi-zone supplements (`AU`, `BR`, `CA`, `FM`, `RU`), omitting zero coordinates for uninhabited `BV`/`HM` in `countries.json` (`Option<Coordinates>` / `Coordinates | None` stays `None`).
- **Versioning:** CalVer (`v1.YYYYMMDD.N`) in Go; SemVer (`0.1.0`, `0.2.0`, ...) + `DATA_VERSION` in Rust and Python.
- **Package names:** `choros` on both crates.io and PyPI.
- **Cross-language benchmarks:** `internal/crossbench.py` and `docs/cross-language-performance.md` in `choros` (unit-tested in Go CI; full 3-way runs at milestones).

**Status**
- **Phase 1 (done):** `choros-rs` `#7`–`#10` and `choros-py` `#5`–`#9` are merged on `main`.
- **Phase 1b (done in Go):** `choros#80` (`crossbench`) and `choros#81` (`primaryZones` + omitted zero export coordinates) are merged; cutting `v1.20261229.0` to publish the updated `choros-data` export.

**Phase 2: pre-`0.1.0` harden & publish**
1. Update both ports to `choros-data-v1.20261229.0` (`scripts/update-data.sh v1.20261229.0`) and handle omitted `coordinates` directly in each generator.
2. `choros-rs`: emit static sorted code and pre-folded name tables in `choros-gen` with zero-alloc ASCII code comparisons (removing the linear scan and ~135k allocations in `conformance.base`), update `Cargo.toml` metadata, add Windows CI + `.gitattributes`, and add a crates.io OIDC release workflow.
3. `choros-py`: re-export `Subdivision` from `choros`, use list accumulation for `_BY_COUNTRY`/`_BY_PARENT` import init, add `mypy` strict check + Windows CI + `.gitattributes`, refresh `README.md`, and add a PyPI OIDC release workflow.
4. Refresh the 3-way `crossbench.py` baseline in `choros/docs/cross-language-performance.md`, redraw the Rust and Python cards/social previews for the module API (`country::by_alpha2` / `country.by_alpha2`), verify `choros` availability on crates.io and PyPI, date changelogs, tag `v0.1.0`, publish, and add registry install instructions.

**Phase 3: `0.2.0`, holidays & automation**
5. Holiday lookup, coverage and business days for 47 countries and 113 subdivisions, checked against the export's test cases. A year without data is an error, never "no holiday".
6. Enable Rust and Python probes in `choros/internal/crossbench.py --suite holidays`.
7. Add a workflow in each repo that opens a PR when a new Go release publishes new data.

**Later:** localized names, time zones, phone, address.
