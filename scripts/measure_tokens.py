#!/usr/bin/env python3
"""Estimate token counts for text files using tiktoken when installed.

This is a local estimator, not an API usage or billing report. For exact counts,
use the tokenizer and usage telemetry of the target model/provider.
"""
from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--encoding", default="o200k_base")
    args = parser.parse_args()

    try:
        import tiktoken
    except ImportError:
        parser.error("Install tiktoken in your own environment to enable token estimates; no dependency is bundled.")

    encoding = tiktoken.get_encoding(args.encoding)
    total_chars = total_tokens = 0
    for path in args.files:
        text = path.read_text(encoding="utf-8")
        tokens = len(encoding.encode(text))
        total_chars += len(text)
        total_tokens += tokens
        print(f"{path}\tchars={len(text)}\ttokens≈{tokens}")
    print(f"TOTAL\tchars={total_chars}\ttokens≈{total_tokens}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
