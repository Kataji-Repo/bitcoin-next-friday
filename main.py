"""Bitcoin Next Friday: one exact price, one reason.

Written 2026-12-15 with BTC near $45,600, down about 4% in 24 hours
after losing the $47,400 trigger amid heavy long liquidations.  The
call fades Friday rallies while spot bids stay thin.
"""

import os

LINE = (
    "$44,280 next Friday: $463M of long liquidations and a lost $47,400 "
    "trigger leave spot bids thin, so rallies get sold into Friday expiry."
)


def main():
    # The bounty caps the call at 160 characters; fail loudly rather
    # than write an entry the grader would reject for length.
    assert len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
