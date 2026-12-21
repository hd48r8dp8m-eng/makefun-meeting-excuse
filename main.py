"""Entry for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Writes one English sentence (at most 20 words) to /output/entry.txt.
"""
import os

EXCUSE = "Sorry, my calendar reminded me so many times I assumed it was spam."


def main() -> None:
    # Deterministic: same output on every run, no network, no randomness.
    assert len(EXCUSE.split()) <= 20, "excuse must be at most 20 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
