#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes one committed BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt: direction and price path, the single key catalyst,
and an exact invalidation level.

Market basis at build time (8 Dec 2026, ~00:30 UTC): BTC spot ~$47,900
after two higher daily closes off Saturday's $40,833 flush low
(Dec 6 close $46,429, Dec 7 close $47,541); the 24h high is $48,750
and the Dec 7 low is $45,867. The call commits to a push through
$48,750 closing at $50,200 on short covering into the $50,000 round
number, invalidated by a 4-hour close below $45,800.
"""

import os

CALL = (
    "Tomorrow BTC pushes through $48,750 and closes at $50,200 as shorts "
    "stacked above that high cover into the $50,000 round number. "
    "The call is dead on a 4-hour close below $45,800."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
