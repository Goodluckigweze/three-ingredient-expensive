"""The 3-Ingredient Home Recipe That Tastes Expensive.

One line, at most 160 characters, exactly three cheap ingredients
(carrots, miso, butter) and the one small trick that makes it taste
like fine dining: halve the carrots lengthways and sear them
cut-side down in a dry pan before any glaze goes in. The flat cut
face caramelises against the heat, then miso butter glazes it
salty, savoury and glossy, with the salt and umami built in.
"""

LINE = "Carrots, miso, butter: halve 500g carrots lengthways, sear cut-side down in dry pan 6 min; glaze 30g butter + 1 tbsp miso, 2 min. Caramel-sweet, salty, glossy."


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    assert LINE.isascii(), "entry must be ASCII"
    try:
        with open("/output/entry.txt", "w", encoding="ascii") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="ascii") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
