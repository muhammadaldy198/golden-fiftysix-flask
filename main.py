# SPDX-License-Identifier: MIT
import os

# Golden Fifty-Six Decigram: 56g, 10.1g fragrance + 45.9g alcohol.
# Vanilla heaviest 1.9g, bergamot smallest 0.1g. Checkpoints 3.8/7.2/10.1.
RECIPE = (
    "Golden Fifty-Six Decigram, a J'adore-inspired perfume for "
    "one 56g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 45.9g perfumer's "
    "alcohol, base first: vanilla 1.9g, musk 1.1g, cedar 0.5g, "
    "blackberry 0.3g; scale checkpoint 3.8g, reweigh if it "
    "misses. Heart next: jasmine 1.3g, rose 0.8g, "
    "lily-of-the-valley 0.4g, tuberose 0.3g, freesia 0.2g, plum "
    "0.2g, orchid 0.1g, violet 0.1g; checkpoint 7.2g. Top last: "
    "pear 1.1g, magnolia 0.5g, melon 0.4g, peach 0.4g, mandarin "
    "0.4g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "10.1g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
