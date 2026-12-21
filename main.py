"""AI stocks or Bitcoin, one line, one year out.

The call commits to AI stocks with no hedge. The reason is a
single mechanism a reader grasps in one pass: earnings
compound. Quarterly profits, buybacks and reinvestment give
AI stocks an internal engine that grows value while you hold
them. Bitcoin has no cash flow, so its price compounds only
if a later buyer pays more, which the greater-fool phrase
names bluntly. Repeating the verb compound on both sides
makes the contrast memorable and symmetrical: one side
compounds by itself, the other needs a volunteer. Revision:
buybacks are named as the second use of those earnings and
Bitcoin is said to earn nothing, so the mechanism is cash
flow versus resale, not momentum. Both assets are named,
the winner is stated first, and the line stays inside the
180-character limit.
"""

import os
import stat

LINE = (
    "AI stocks win the next 12 months: their earnings compound "
    "every quarter and fund buybacks, while Bitcoin earns "
    "nothing — it needs a greater fool just to compound at all."
)
LIMIT = 180


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


if __name__ == "__main__":
    main()
