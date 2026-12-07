"""Write one Bitcoin Christmas Day price call to /output/entry.txt.

This script exists for a make.fun bounty: "Christmas Day Bitcoin Call:
The Best-Reasoned BTC Forecast". It holds a single short English
analysis of Bitcoin, built only from facts verified on 7 Dec 2026, and
ends with one concrete Christmas Day 2026 price call plus a range and a
stated confidence. It checks the text fits inside the bounty's
1-800 character gate, then writes it out as UTF-8. It needs nothing
beyond the Python standard library, so it runs wherever python3 is
installed.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on Dec 7 after a brutal weekend: it fell to $40,953, "
    "its lowest since January 2024, on fears AI could break encryption, then rebounded - "
    "Dec 5 closed at $43,079 after a $40,833 low, and Dec 6 closed near $47,201. "
    "The 30-day drop is 38% and the year-to-date fall 47%, yet $45-47 billion of daily volume "
    "shows buyers still active at these levels. With post-halving issuance of only ~450 BTC a day "
    "since April 2024, new supply is thin, so a fear-driven overshoot tends to snap back. "
    "Christmas Day call: $49,000, range $42,000-$56,000, confidence 55%. "
    "This call is wrong if BTC closes below $41,000 or a credible AI-encryption breakthrough emerges - "
    "then the $40,000 level breaks and a deeper leg down follows."
)

MAX_LEN = 800


def main():
    """Check the entry length, then write it to /output/entry.txt."""
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise ValueError(
            f"ENTRY must be between 1 and {MAX_LEN} characters, got {len(ENTRY)}"
        )
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
