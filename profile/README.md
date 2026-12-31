<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/banners/org-light.png">
    <img src="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/banners/org-dark.png" width="100%" alt="Tabularium Orbis — The world's record office">
  </picture>
</p>

<p align="center">
  <b>Open reference data, and the libraries that put it to work.</b><br>
  Countries, currencies, languages, holidays and time zones, ready to use offline.
</p>

## Choros

<p align="center">
  <a href="https://github.com/tabularium-orbis/choros"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-light.png"><img src="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-dark.png" width="32%" alt="Choros for Go"></picture></a>
  <a href="https://github.com/tabularium-orbis/choros-rs"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-rs-light.png"><img src="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-rs-dark.png" width="32%" alt="Choros for Rust"></picture></a>
  <a href="https://github.com/tabularium-orbis/choros-py"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-py-light.png"><img src="https://raw.githubusercontent.com/tabularium-orbis/.github/main/brand/cards/choros-py-dark.png" width="32%" alt="Choros for Python"></picture></a>
</p>

[Choros for Go](https://github.com/tabularium-orbis/choros), [Choros for Rust](https://github.com/tabularium-orbis/choros-rs), and [Choros for Python](https://github.com/tabularium-orbis/choros-py) provide full 15-package catalog parity from the same pinned Choros data export, verified against the same cross-language conformance vectors. None of them has runtime dependencies.

```sh
go get github.com/tabularium-orbis/choros
cargo add choros
pip install choros
```

```go
country, ok := choros.ByAlpha2(choros.BR)
if ok {
	fmt.Println(country.Name, country.Alpha2.Flag()) // Brazil 🇧🇷
}
```

## What's in Choros

| Look up | Packages | Sources |
| --- | --- | --- |
| Countries and subdivisions | [choros](https://github.com/tabularium-orbis/choros), [subdivision](https://github.com/tabularium-orbis/choros/tree/main/subdivision), [historic](https://github.com/tabularium-orbis/choros/tree/main/historic) | ISO 3166, UN M.49 |
| Names and languages | [names](https://github.com/tabularium-orbis/choros/tree/main/names), [search](https://github.com/tabularium-orbis/choros/tree/main/search), [locale](https://github.com/tabularium-orbis/choros/tree/main/locale) | CLDR, BCP 47, ISO 639, ISO 15924 |
| Money, phones and addresses | [currency](https://github.com/tabularium-orbis/choros/tree/main/currency), [phone](https://github.com/tabularium-orbis/choros/tree/main/phone), [address](https://github.com/tabularium-orbis/choros/tree/main/address) | ISO 4217, libphonenumber, libaddressinput |
| Working days and time zones | [holidays](https://github.com/tabularium-orbis/choros/tree/main/holidays), [timezone](https://github.com/tabularium-orbis/choros/tree/main/timezone) | Published calendars, IANA, CLDR |
| Borders, groups, defaults and travel | [geo](https://github.com/tabularium-orbis/choros/tree/main/geo), [group](https://github.com/tabularium-orbis/choros/tree/main/group), [preferences](https://github.com/tabularium-orbis/choros/tree/main/preferences), [travel](https://github.com/tabularium-orbis/choros/tree/main/travel) | CLDR, coordinates, electrical & plug standards |

Each release carries a fixed snapshot of its data. The [manifest](https://github.com/tabularium-orbis/choros/blob/main/internal/gen/data/MANIFEST.json) records upstream revisions and checksums, the [provenance audit](https://github.com/tabularium-orbis/choros/blob/main/docs/data-provenance-audit.md) explains where each source comes from, and [cross-language performance](https://github.com/tabularium-orbis/choros/blob/main/docs/cross-language-performance.md) compares Go, Rust, and Python footprints and latencies.

<p align="center">
  <a href="https://pkg.go.dev/github.com/tabularium-orbis/choros">Go docs</a>
  ·
  <a href="https://docs.rs/choros">Rust docs</a>
  ·
  <a href="https://pypi.org/project/choros/">PyPI</a>
  ·
  <a href="https://github.com/tabularium-orbis/.github/blob/main/CONTRIBUTING.md">Contributing</a>
  ·
  <a href="https://github.com/tabularium-orbis/.github/blob/main/brand/brand-book.pdf">Brand book</a>
</p>
