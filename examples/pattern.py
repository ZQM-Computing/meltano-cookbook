#!/usr/bin/env python3
"""Summarize extractors and loaders from a Meltano plugin fixture.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"plugins":{"extractors":["tap-postgres"],"loaders":["target-jsonl"]}}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    plugins = data.get("plugins", {})
    extractors = sorted(plugins.get("extractors", []))
    loaders = sorted(plugins.get("loaders", []))
    return {"extractors": extractors, "loaders": loaders, "count": len(extractors) + len(loaders)}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
