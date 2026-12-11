"""One Line for 2027: Bitcoin and AI — entry program.

Writes one honest prediction (176 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = (
    "I expect Bitcoin to end 2027 between $80,000 and $160,000, while "
    "thousands of AI agents get their own wallets but still make under "
    "1% of BTC payments — custody before commerce."
)


def get_line():
    # Honest, checkable, hedged: a price range the end of 2027 can prove
    # wrong, plus a share-of-payments threshold. The thought is the order
    # of arrival — agents get custody (wallets) before they do commerce
    # (payments). Gate: 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
