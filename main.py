"""Luxury Vanilla Coffee Room Scent Recipe entry.

Whole-gram simmer recipe with timed steps and balance corrections.
"""

ENTRY = "Luxury Vanilla-Coffee Room Scent (weigh on a 1 g scale): Toast 30 g coarsely ground coffee in a dry pan 2 minutes, until fragrant but not smoking. Add 500 g water, 20 g brown sugar, 10 g orange peel, 5 g cocoa, 2 g cinnamon, 1 g clove and 1 g salt; simmer on lowest heat 20 minutes, never boiling—steam and pinhead bubbles. Off heat, stir in 5 g vanilla extract, rest 10 minutes, strain into a wide ceramic bowl. Place 2 m from seating: within 15 minutes it should read warm vanilla first, coffee second, orange last at arm's length. If coffee dominates, stir in 5 g sugar and 2 g vanilla; if sweetness dominates, steep 10 g coffee 5 minutes. Refresh with 100 g hot water after 2 hours; discard after 4 hours. Room scent only—no skin, no flame, never leave simmering unattended."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
