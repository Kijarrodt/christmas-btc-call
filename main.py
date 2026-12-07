"""Christmas Day Bitcoin call: a tight BTC outlook for 25 Dec 2026.

Writes the analysis to /output/entry.txt and prints it.
"""

import os

OUT = "/output/entry.txt"

CALL = 49_000
LOW = 42_000
HIGH = 56_000
CONFIDENCE = 55

INTRO = (
    "Bitcoin enters December consolidating after its post-halving peak, "
    "with spot ETFs holding the marginal bid and exchange balances near "
    "multi-year lows. Three drivers decide Christmas Day."
)

DRIVERS = [
    "First, ETF flows: spot ETFs absorbed roughly 500k BTC in 2024-25; "
    "inflows above $200M a day lift price, a week of net outflows breaks the bid.",
    "Second, supply: the April 2024 halving cut issuance to 450 BTC a day, "
    "so modest demand tightens the market fast.",
    "Third, macro: a December Fed cut lifts risk appetite, while sticky "
    "inflation and a strong dollar cap gains.",
    "Funding is neutral, so no crowded long waits to be flushed.",
]

CALL_LINE = (
    f"Call: BTC ${CALL:,} on Christmas Day 2026, range ${LOW:,}-${HIGH:,}, "
    f"confidence {CONFIDENCE}%. Wrong if ETF flows turn negative for two "
    "straight weeks or the Fed signals no cuts in 2027."
)

TEXT = " ".join([INTRO, *DRIVERS, CALL_LINE])


def main() -> None:
    assert LOW <= CALL <= HIGH, "call must sit inside its range"
    assert 1 <= len(TEXT) <= 800, f"entry must be 1-800 chars, got {len(TEXT)}"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
