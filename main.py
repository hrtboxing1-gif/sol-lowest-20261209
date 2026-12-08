import os

# Forecast 2026-12-09 ~03:00 CST: SOL 24h low $56.85.
# SOL $60.65, 24h low $58.76, rejected at $62.80; BTC $47,576 wobbling
# near the $46k-$48k zone. A break of $58.76 opens the next leg down.

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip() + "\n"
    # Gate: the entry must be 1-180 chars of non-blank UTF-8 text.
    assert 1 <= len(text.strip()) <= 180, "entry.txt must be 1-180 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
