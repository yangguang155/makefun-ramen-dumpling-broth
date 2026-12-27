"""A ramen whose broth is the dumplings' own cooking water.

The bounty asks for one sentence, 200 characters or fewer, that gives
a complete ramen recipe someone could cook tonight: broth, noodles,
seasoning, toppings, and one memorable trick. Most one-line ramen
recipes fail the same way — they name a broth nobody has ("rich
tonkotsu", "simmering dashi") and spend their characters on praise
instead of quantities. This entry goes the other way. Everything in
the bowl comes from one bag of frozen dumplings and a kettle's worth
of water: the dumplings boil first and their starchy cooking water,
seasoned with soy, chili crisp and sesame oil, becomes the broth.
Nothing is bought for the soup, nothing is thrown away, and the
topping is the thing that made the broth.

The memorable trick is the second cooking of the dumplings. Boiled
dumplings in soup are soft on soft; taking them out and crisping
their bottoms for one minute while the noodles cook gives the bowl a
fried, golden surface to bite through before the soup softens it.
That contrast — crisp bottom, slippery noodle, glossy starchy broth
— is what a bowl built from a freezer bag is not supposed to have,
and it costs no extra ingredient, only the minute the noodles were
going to take anyway.

All this module does is write that one line, exactly as authored, to
``entry.txt`` in the output directory: no extra lines, no trailing
newline, no helpful commentary appended. The recipe lives or dies in
the single line, so the code keeps out of its way.
"""

import os

# How the recipe is built, beat by beat — at exactly 200 characters
# there is no room for a beat that does not earn its keep:
#
#   1. The broth builds itself. Six frozen dumplings in 500ml of
#      water for 6 minutes is both the topping and the soup base:
#      the wrappers shed starch into the water, and a little filling
#      flavour always escapes. "Starchy broth" is the whole claim —
#      the water is already seasoned by the cooking, it only needs
#      direction.
#   2. The tare is three numbers. 1 tbsp soy for salt and depth,
#      1 tsp chili crisp for heat and its fried aromatics, 1/2 tsp
#      sesame oil for the nutty top note. Whisked into hot starchy
#      water the oils emulsify instead of floating in beads, which
#      is why the line says "till glossy": gloss is the visible
#      check that the emulsion took, the failure checkpoint a cook
#      can actually see from above the pot.
#   3. The noodles cook in the broth, 70g for 2 min, so they pick
#      up seasoning and give back a little more starch. 70g is a
#      deliberate, slightly small portion: six dumplings are already
#      in the bowl, and a full 100g brick would crowd them out.
#   4. The trick lands last. The dumplings, lifted out before the
#      noodles went in, get their bottoms crisped for 1 min and go
#      back on top with scallions. Crisp-then-soup is the texture
#      nobody expects from a freezer-bag bowl, and it is the detail
#      that makes the recipe worth remembering rather than merely
#      worth cooking.
#
# Quantities I argued with myself about: 500ml is enough broth for
# one deep bowl without diluting the starch; less water and the
# noodles drink the soup, more and the gloss never forms. Six
# dumplings is the count that covers the surface of a normal bowl
# in one layer — the topping should read as a topping, not a stew.
# The 2-minute noodle time assumes the thin instant-style noodles
# most people actually have; fresh ramen noodles would want 90
# seconds, but the line has no characters left to say so, and
# undercooked-by-30-seconds beats soupy every time.
ENTRY = (
    "Boil 6 frozen dumplings in 500ml 6 min, out, crisp bottoms 1 min; "
    "whisk 1 tbsp soy+1 tsp chili crisp+1/2 tsp sesame oil into starchy "
    "broth till glossy, cook 70g noodles 2 min, top dumplings+scallions."
)


def output_file_path():
    """Work out where ``entry.txt`` should land.

    The runner tells us the destination through the
    ``MAKEFUN_OUTPUT_DIR`` environment variable; when it says nothing
    we fall back to ``/output``, which is where the bounty harness
    expects to collect the result. Returning the full file path (not
    just the directory) keeps ``main`` focused on the writing itself.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Resolve the destination first, then make sure its directory
    # actually exists — the harness may hand us a fresh path that
    # nobody has created yet, and failing over a missing folder would
    # be a sillier ending than the recipe's own.
    target = output_file_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)

    # Self-check before writing, so a careless future edit fails
    # loudly here instead of silently shipping a broken entry: the
    # bounty wants one single sentence of at most 200 characters,
    # with no line breaks hiding inside it. (For the record, the
    # current line runs exactly 200 characters — the full budget,
    # spent on quantities rather than adjectives.)
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 0 < len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"

    # Write the entry exactly as authored. Validation note: the
    # output must be a single line with no trailing newline, so we
    # write ENTRY and nothing else — no print(), no added "\n".
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()


# A note from the last pass, on what got cut to reach 200: the
# scallions lost their quantity, the dumplings lost their filling,
# and the bowl lost its warming. All three were nice; none of them
# changed whether the bowl works. What I would not cut, even at 180,
# is "till glossy" — it is the only instruction in the line that
# tells the cook what success looks like instead of merely what to
# do, and a one-line recipe that cannot be checked while cooking is
# just a slogan with numbers. The crisp bottoms are the other
# untouchable: without them this is dumpling soup with noodles,
# a fine thing that nobody remembers. With them, the freezer bag
# produces a texture contrast that restaurants charge for, and the
# line earns its trick instead of announcing one.
