"""One text from an empty desk mug at 3 PM, 160 chars max.

Brief: clearly a message from the mug first, then the twist, the
mug's voice, tight fit inside the cap, clean everyday humour.
Drafts scored on those; texting register sells the sender.
"""
import os
from pathlib import Path

# The plant draft wins: "u up?" is pure texting voice, the 11:04
# timestamp makes the neglect specific, and the plant comparison
# lands the twist in the back half.
CANDIDATES = [
    (9, "u up? it's me, your mug, empty since 11:04, watching you "
        "water a plant that never once kept you awake in a meeting"),
    (7, "hey. day 3 of being 'washed later'. refill me by 3:15 or "
        "i start telling the kettle what you said about decaf"),
    (6, "this is your mug. i held your morning together and got "
        "abandoned next to a sticky note that just says 'synergy'"),
    (5, "refill pls. i can see the coffee machine from here and "
        "frankly it looks like it's doing fine without you too"),
]


def text():
    return max(CANDIDATES)[1]


if __name__ == "__main__":
    line = text()
    assert "\n" not in line and 1 <= len(line) <= 160, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
