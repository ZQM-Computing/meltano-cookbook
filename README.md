# Meltano Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A **Meltano cookbook** — Singer-based ELT pipelines as code. Planned in the Docker set; deployment pending on the fleet. Patterns are planned from the design, not yet from verified runs. It is intended for Data engineers who define ELT pipelines in versioned configuration. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** Meltano patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Who this is for

Data engineers who define ELT pipelines in versioned configuration.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

See also [Plugin configuration and state handling](docs/plugin-configuration-and-state.md) for workflow, configuration, validation, and failure-mode guidance.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- Meltano via Docker or pip
- Postgres or DuckDB as a destination
- Source credentials, kept out of repos

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Summarize extractors and loaders from a Meltano plugin fixture. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
meltano-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [dlt-cookbook](https://github.com/ZQM-Computing/dlt-cookbook) — ELT pipelines from Python into Postgres and DuckDB
- [airbyte-cookbook](https://github.com/ZQM-Computing/airbyte-cookbook) — Connector-based ELT into Postgres and DuckDB
- [dbt-cookbook](https://github.com/ZQM-Computing/dbt-cookbook) — SQL transformations, models, and tests on Postgres
