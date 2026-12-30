# Installation and runtime prerequisites

## Current offline pattern

The extractor/loader fixture is processed using standard-library Python and bundled data. It does not require Meltano, Postgres, DuckDB, credentials, or network access.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Meltano runtime

The README lists Meltano via Docker or pip but does not pin a version or include a verified project environment. For live plugin execution, use the official [Meltano installation documentation](https://docs.meltano.com/guide/installation/) and select a specific release. Record Python, Meltano, Singer tap/target versions, plugin lock state, and destination adapter versions before claiming reproducibility.

Use an isolated project and disposable database destination. Source credentials must be injected through a secret manager or untracked local environment; never commit them. The repository's offline fixture does not validate a live Singer extraction or load.

**Status: offline fixture runnable; live Meltano/plugin/destination environment not pinned or validated.**
