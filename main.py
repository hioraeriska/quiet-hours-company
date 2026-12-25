"""Quiet Hours: write the whole visit to /output/entry.txt."""

import os

ENTRY = """Quiet Hours. Sold to: Solo plumbers who take their own calls. Price: $9 a month.
The page: [a drawing] / Quiet Hours / Out-of-office replies for solo plumbers. Emergencies ring through; everything else waits politely. / $9 a month / An example, written for…
The Visitor, 72 out of 100: Solo plumber, $9 a month, and I still can't tell how it starts. What does the buyer send, and what comes back?
The page now: [a drawing] / Quiet Hours / Out-of-office replies for solo plumbers. Emergencies ring through; everything else waits politely. / $9 a month / You send: your hours, your emergency rule, and when you answer routine calls. / You get back: one ready reply in your voice for nights, weekends, and jobs under a floor. / An example, written for nobody yet: / Before: "Closed. Call later." / After: "I'm under a floor until 4. Burst pipe? Ring twice — the…
The Visitor, 91 out of 100, it stays: Hours and emergency rule in, one ready reply out. Now I see the deal, and the example sounds tired."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
