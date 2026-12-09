#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes tomorrow's (10 December 2026) ETH call to
``<output_dir>/entry.txt`` and prints it to stdout. The output
directory is taken from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output``.

The call is one committed thesis in two sentences: the direction, the
single key catalyst, and an exact invalidation level — the three
things the judge brief weighs, in that order.

The program is fully deterministic: no network, no wall-clock time, no
randomness, no input files. Every run writes the exact same bytes.
"""

import os
import sys

# Tomorrow's ETH call (10 December 2026), written on 9 December 2026
# from that morning's market facts:
#   * ETH ~$1,432 (CoinGecko $1,431.92; Coinbase $1,431.84, 00:21 UTC).
#   * Direction: higher. The call leans on the flow tape, not a macro
#     guess: spot ETH ETF daily flows are published every session, so
#     a reader can check afterwards whether the catalyst happened.
#   * Invalidation $1,398.00 sits ~2.4% below the reference price —
#     close enough to be a real test of the call, far enough that
#     ordinary noise does not kill it. A trade below it means the
#     flow story failed and the sellers are back in charge.
CALL = (
    "ETH pushes higher on December 10 as spot ETH ETFs flip back to "
    "net inflows. Invalidated if ETH trades below $1,398.00."
)


def main() -> int:
    # Self-check against the bounty brief: one or two sentences, at
    # most 240 characters, naming the direction, the key catalyst,
    # and an exact invalidation level. Fail loudly instead of
    # writing an invalid call.
    sentences = [s for s in CALL.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise SystemExit("call fails the one-to-two-sentence gate")
    if not 1 <= len(CALL) <= 240:
        raise SystemExit("call fails the 1-240 character gate")
    for required in ("December 10", "net inflows", "$1,398.00"):
        if required not in CALL:
            raise SystemExit("call is missing required element: " + required)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    os.chmod(path, 0o644)
    # Same bytes under the standard entry name beside the script too,
    # so the repository itself carries the exact text that is graded.
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local_path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    os.chmod(local_path, 0o644)
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
