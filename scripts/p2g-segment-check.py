#!/usr/bin/env python3
"""Redacted Path to Greatness segment checker for the Yellow Beacon workflow.

Inputs are clue answers, not keys. The upstream oracle's segment function returns
an 8-byte plaintext fragment on a match; this wrapper deliberately never prints it.
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

def stop(message: str, code: int) -> int:
    print(message)
    return code

try:
    segment = int(os.environ.get("SEGMENT", ""))
    left_raw = os.environ.get("LEFT_ANSWER", "")
    right_raw = os.environ.get("RIGHT_ANSWER", "")
    oracle_path = Path(os.environ["ORACLE_PATH"])
    if segment not in (1, 2, 3, 4):
        sys.exit(stop("ERROR: segment must be 1, 2, 3, or 4.", 2))
    if len(left_raw) > 128 or len(right_raw) > 128:
        sys.exit(stop("ERROR: clue-answer input is too long.", 2))

    spec = importlib.util.spec_from_file_location("p2g_oracle", oracle_path)
    if spec is None or spec.loader is None:
        sys.exit(stop("ERROR: pinned puzzle oracle is unavailable.", 2))
    oracle = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(oracle)

    clue_left, clue_right = oracle.SEGMENTS[segment][3]
    left = oracle.normalise_answer(clue_left, left_raw)
    right = oracle.normalise_answer(clue_right, right_raw)
    expected_left = oracle.ANSWER_LEN[clue_left]
    expected_right = oracle.ANSWER_LEN[clue_right]
    if len(left) != expected_left or len(right) != expected_right:
        sys.exit(stop(
            f"NO MATCH: normalized lengths are {len(left)} and {len(right)}; "
            f"expected {expected_left} and {expected_right}.", 1
        ))
    try:
        key = (left + right).encode("ascii")
    except UnicodeEncodeError:
        sys.exit(stop("NO MATCH: clue answers must normalize to ASCII.", 1))

    if len(key) != 32:
        sys.exit(stop("NO MATCH: normalized pair is not a 32-byte AES key.", 1))

    # The returned 8-byte fragment is intentionally held only in memory.
    fragment = oracle.segment_oracle(segment, key)
    if fragment is None:
        sys.exit(stop(f"NO MATCH: segment {segment}.", 1))
    sys.exit(stop(f"MATCH: segment {segment}; decrypted fragment withheld.", 0))
except SystemExit:
    raise
except Exception:
    # Keep exception text out of public logs; it could include candidate material.
    sys.exit(stop("ERROR: checker failed; inspect the pinned source/runtime privately.", 2))
