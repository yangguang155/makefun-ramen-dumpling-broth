"""Editor's notes on a bowl assembled from a freezer staple.

I treated the 200-character limit as a shopping constraint before a
writing one. A recipe that begins by assuming homemade stock, dashi,
or a long-simmered pork broth may read beautifully, yet it asks the
cook to have done the hard part yesterday. The interesting problem
is the opposite: what is already in an ordinary kitchen, and can it
supply the soup, the topping, and the surprise without a special
trip to the store?

Frozen dumplings turned out to be the answer because their cooking
liquid is normally poured down the sink. While the wrappers heat,
they release starch; a little fat and seasoning from the filling
also finds its way into the water. That cloudy liquid already has
body, so it needs seasoning rather than replacement. Soy supplies
the savoury base, chili crisp brings heat plus toasted aromatics,
and a restrained amount of sesame oil perfumes the bowl. Whisking
them into hot, starchy water disperses the oils through the broth.
The resulting sheen is useful feedback: if the surface still looks
like separate droplets, the mixture has not come together.

The dumplings then get a second, contrasting treatment. If they
returned to the bowl exactly as they left the water, every bite
would be tender in the same way. A minute spent browning their
bases introduces a crisp edge that gradually relaxes once it meets
the broth. It also fits the schedule instead of extending it: that
minute overlaps the short noodle-cooking window. No separate garnish
has to be invented, because the ingredient that flavoured the soup
becomes the topping.

This program intentionally does almost nothing beyond protecting
the finished sentence. It writes the line once, with no decoration,
so the submitted artefact is the recipe itself rather than a
presentation around it.
"""

import os

# Editorial choices embedded in the line:
#
# * Six dumplings are both a generous topping and enough wrapper
#   surface to cloud 500ml of water. Fewer would make the broth feel
#   thin; many more would turn the noodles into a side dish. The
#   500ml volume leaves a proper bowlful after the noodles absorb
#   some liquid, while keeping the starch concentrated enough to
#   carry the oils.
# * Six minutes is written for dumplings cooked from frozen. It is
#   long enough for the centres to heat and the wrappers to give up
#   starch, but the recipe does not ask for a rolling, destructive
#   boil that would split them before they can be browned.
# * The seasoning ratio is deliberately uneven. A tablespoon of soy
#   has to season the full bowl. Chili crisp is held to a teaspoon
#   because it contributes solids and heat as well as oil. Sesame
#   oil gets only half a teaspoon: at a full teaspoon its aroma
#   would cover the dumpling flavour the broth was built to retain.
# * Seventy grams of noodles keeps the proportions honest. This is
#   not a standard noodle portion with dumplings added as an
#   afterthought; the dumplings are half the meal. Two minutes suits
#   the thin noodles most likely to be beside them in a pantry, and
#   cooking those noodles in the seasoned liquid means they absorb
#   flavour while contributing a little more starch.
# * The semicolon separates preparation from assembly. First the
#   dumplings are cooked and browned; then the broth is seasoned,
#   the noodles are cooked in it, and everything is reunited. That
#   order prevents the crisp bases from sitting in soup while the
#   rest of the bowl is still being made.
#
# What was cut, and why:
#
# * No egg, nori, garlic, vinegar, or stock cube. Each could improve
#   some other bowl, but each also weakens the central proposition
#   that one freezer bag can do the work. An egg would need its own
#   timing, and vinegar would start an argument about balance that
#   200 characters cannot settle responsibly.
# * No dumpling filling is specified. Pork, chicken, or vegetable
#   versions all release starch, and naming one would make the
#   recipe narrower without making it clearer.
# * No quantity is given for scallions. They are a fresh garnish,
#   not a structural ingredient, so the cook's handful is more
#   useful than a false precision bought with characters needed for
#   the broth ratio.
# * The pan and any film of oil for browning are left implicit.
#   "Crisp bottoms" already tells an experienced cook what action
#   is required; spelling out the equipment would cost space while
#   adding little judgement.
# * There is no instruction to warm the bowl or rest the noodles.
#   Both are pleasant refinements, but neither changes whether the
#   broth emulsifies or whether the texture contrast survives.
ENTRY = (
    "Boil 6 frozen dumplings in 500ml 6 min, out, crisp bottoms 1 min; "
    "whisk 1 tbsp soy+1 tsp chili crisp+1/2 tsp sesame oil into starchy "
    "broth till glossy, cook 70g noodles 2 min, top dumplings+scallions."
)


def output_file_path():
    """Return the path of the file that receives the entry.

    The execution environment may choose the destination directory
    through ``MAKEFUN_OUTPUT_DIR``. If it does not, ``/output`` is
    the conventional collection point, so the function falls back
    there rather than guessing a location beside this source file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Create the destination directory if the runner has supplied a
    # path that does not exist yet. This keeps a clerical setup
    # issue from obscuring whether the entry itself is valid.
    target = output_file_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)

    # Check the two properties the format depends on before writing:
    # the recipe must occupy one line, and it must fit the stated
    # 200-character ceiling. Failing here is preferable to producing
    # an artefact that looks complete but breaks the rules.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 0 < len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"

    # Write the constant exactly as it stands. In particular, do
    # not append a newline: the file should contain the sentence
    # and nothing that could be mistaken for part of the entry.
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()


# Final editorial judgement: the line succeeds if a reader can see
# the whole sequence without needing a separate ingredient list.
# Its economy comes from reuse rather than omission alone—the
# dumplings flavour the liquid, leave it so they can brown, and
# return as the topping. I would protect that chain of reuse before
# protecting any individual garnish. If characters had to be found
# in a future revision, the scallions could go first; removing the
# browning step or the visual cue for the emulsion would leave a
# serviceable noodle soup, but it would no longer be this recipe.
