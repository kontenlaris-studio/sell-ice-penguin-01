"""Sell Ice to a Penguin in One Line.

A single sales line pitched to a penguin: every bird in the colony
stands on the same free ice, but this cube costs just three pebbles and
arrives with a pebble already frozen inside it, so the buyer never
loses its nest rock again. The joke grows out of the penguin's real
pebble economy — Adélie and chinstrap penguins guard and steal nest
pebbles — and the punch lands in the final clause. The sale is
genuinely convincing because it solves a problem only a penguin has:
the colony's pebbles are constantly stolen, so a pebble sealed inside
ice is the one nest rock nobody can take. The runner-up line sold
seal-shaped ice instead, but its pitch was backwards — a seal shape
would attract leopard seals, not repel them — so the pebble cube won
on the brief's own order: on subject, funny, convincing, original.
"""

import os

ENTRY = "Every penguin in this colony stands on the same free ice — but mine costs just 3 pebbles and comes with one already frozen inside, so you'll never lose your nest rock again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
