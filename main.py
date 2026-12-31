import os

# Whole Poster entry: writes the exact poster text to /output/entry.txt.
TEXT = """A poster for Rainy Side B, a record shop.

The words: RAIN OUTSIDE. SIDE B.
Under them: One record for the window seat, the kettle, and nobody calling.
What one sees: One huge black record fills the glass, a single blue raindrop sliding down its groove.

The person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired Alder 14, and not me.

Tomorrow a first customer comes: one record for a rainy sunday. I ask $16, and I promise: A rainy-Sunday record, cleaned and play-tested, or swap it free.

Poster number 715, chosen once, code A62324"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
