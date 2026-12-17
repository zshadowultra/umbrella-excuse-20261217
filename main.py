"""Entry for make.fun bounty u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68."""
import os

ENTRY = "I didn't vanish. I declined to be the only one getting wet for both of us."


def main():
    assert 1 <= len(ENTRY.encode("utf-8")) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
