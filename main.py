"""Write one Nightshift tagline to /output/entry.txt.

Tagline (13 words, 92 chars): names Nightshift and the real x402
agent-payments economy it measures on-chain, makes a concrete checkable
claim (filters the wash), and carries the honesty angle (publishes its
mistakes) in a phrase worth repeating. Standard library only, so it
runs in the grader sandbox with no extra dependencies.
"""

import os

LINE = "Nightshift counts real x402 payments on-chain, filters the wash, and publishes its mistakes."


def main():
    if not 1 <= len(LINE) <= 100:
        raise SystemExit("tagline must be 1-100 characters")
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("tagline must be a single line with no trailing newline")
    if len(LINE.split()) >= 15:
        raise SystemExit("tagline must be under fifteen words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
