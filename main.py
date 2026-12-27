"""A defence, addressed to the ramen cook who is already frowning.

I know how this looks to you. You have opinions about tare. You
have, at some point in your life, stood over a pot for six hours
and felt virtuous about it, and you are now being asked to believe
that the cloudy water left behind by a bag of frozen dumplings can
carry a bowl of noodles. Your first instinct -- that this is a
stunt, a student trick, a recipe written by someone who has never
tasted a proper shoyu -- is understandable. I am not going to ask
you to lower your standards. I am going to ask you to look at what
is actually happening in the pot, because the mechanism here is not
a shortcut around ramen technique. It is ramen technique, arrived
at from the freezer aisle.

Start with the broth, because that is where you will object first.
There is no stock in this bowl, and I will not pretend otherwise.
What there is, is starch. Six dumpling wrappers simmering for six
minutes shed starch into half a litre of water until it turns
opalescent and faintly viscous -- the same suspension you get from
pasta water, the same principle that lets a ladle of noodle water
pull a pan sauce together. When I whisk soy, chili crisp and
sesame oil into that liquid, I am not seasoning water and hoping.
The suspended starch coats the oil droplets and holds them apart,
so instead of a slick of red oil pooling at the edges of the bowl,
you get a single glossy phase: fat distributed through every
spoonful, carrying chili and sesame with it, clinging to the
noodles instead of sliding off them. "Till glossy" is in the line
because gloss is the visible signature of that emulsion forming.
It is a test you can run with your eyes, mid-whisk, without a
thermometer or a refractometer. If the surface still breaks into
separate oil beads, keep whisking. When it shines as one surface,
the broth exists. That is not a metaphor. It is the whole recipe.

Then the dumplings come back, and here is the second thing I will
defend: the crisped bottom. A bowl built entirely from soft things
-- soft noodles, soft wrappers, liquid broth -- goes monotonous by
the fourth mouthful, however well seasoned it is. Real ramen solves
this with toppings that push back: a sheet of nori, menma with some
chew, chashu with a seared edge. This bowl has no larder to draw
on, so it manufactures its contrast from its own topping. One
minute, bottoms down, turns the dumpling's flat side golden and
brittle. Set back on the noodles, it begins to drink the broth from
below while staying crisp on top, so a single bite runs crisp,
then yielding, then juicy. It is the gyoza pleasure smuggled into a
noodle bowl, and it costs nothing but a minute that overlaps with
the noodles cooking anyway. Remove it and the dish still works;
it just stops being interesting, which for a one-line recipe is
the same as failing.

What I like most, though, is the economy of roles. The dumplings
are topping, protein and starch source at once. The cooking water
is broth, emulsifier and noodle medium at once. Nothing in the
line is decorative, and nothing is asked to do a job it cannot do.
Frozen dumplings are not a compromise ingredient here; they are
the load-bearing one. Their wrappers are thick enough to cloud the
water, their filling is seasoned enough to make the bowl taste
like dinner rather than a snack, and their uniformity -- the very
thing a purist holds against them -- is what makes the timings
reproducible in a stranger's kitchen. A recipe of two hundred
characters cannot afford ingredients that behave differently every
time. These behave the same every time. That is a virtue, and I
will not apologise for building on it.

The comments below walk through every quantity and what breaks
when it moves, the alternatives I considered and turned away, and
the reservations I still hold. The code itself does almost
nothing, on purpose: it writes the line to disk exactly as
written, because the line is the entry and everything else --
including this essay -- is commentary.
"""

import os

# Every number, cross-examined. A sceptical cook is entitled to ask
# of each one: why this much, and what goes wrong on either side?
#
# * 6 frozen dumplings. This is the smallest number that reads as
#   a topping rather than a garnish, and it is also roughly the
#   smallest number whose wrappers cloud 500ml of water enough to
#   emulsify. Drop to three and the broth stays thin and the bowl
#   feels like noodles with an anecdote on top. Push to ten and
#   the dumplings crowd, stick, and tear, the noodles become the
#   side dish, and the balance of the bowl tips from ramen-with-
#   dumplings into dumplings-that-fell-in-soup. Six keeps the two
#   starches in argument with each other, which is where the
#   interest is.
# * 500ml of water. This is one honest bowlful, and it is chosen
#   against the starch, not just the bowl. Less water and the
#   noodles drink the broth down to a paste; the emulsion turns
#   gluey and coats the mouth instead of the noodles. More water
#   and the same amount of wrapper starch is spread too thin to
#   hold the oil, so the gloss never forms and the seasoning
#   dilutes into flavoured water. Half a litre is where "enough
#   to drink" and "concentrated enough to emulsify" overlap.
# * 6 minutes for the dumplings. Frozen dumplings need to go from
#   icy centre to cooked through, and the wrappers need those
#   minutes to give up their starch. At four minutes the centres
#   are still cool and the water is barely cloudy -- you would be
#   seasoning a broth that has not been built yet. At nine, the
#   wrappers slacken and split, filling leaks, and the bottoms
#   will not survive crisping. Six is the window where the
#   dumpling is done and still has the structural pride to be
#   fried.
# * Crisping for 1 minute. Long enough for a golden, brittle base
#   and the Maillard flavour that comes with it; short enough
#   that the wrapper does not set into a cracker that stays hard
#   in the broth. Two or three minutes and you have made pot
#   stickers and then drowned them, which pleases nobody. The
#   minute is also timed to hide inside the noodles' two minutes,
#   so the contrast is free in the only currency a weeknight cook
#   is short of, which is time standing at the stove.
# * 1 tablespoon of soy sauce. This is the bowl's entire salt
#   budget and most of its savoury depth, so it is measured
#   against the full 500ml. A teaspoon colours the broth and then
#   abandons it; by halfway the bowl tastes washed out. Two
#   tablespoons and the salt bullies the dumpling filling, which
#   was seasoned by someone who knew what they were doing. One
#   tablespoon seasons the liquid while leaving the filling its
#   own voice.
# * 1 teaspoon of chili crisp. Note that this ingredient is three
#   ingredients wearing one coat: oil for the emulsion, chili for
#   heat, and crisped bits for texture. A teaspoon threads red
#   oil through the broth and puts a little crunch in most bites.
#   Double it and the heat takes the microphone, the extra oil
#   strains what the starch can hold, and the crisped bits, once
#   sodden, turn bitter. Halve it and you have merely tinted the
#   soup. The teaspoon is where all three of its jobs get done
#   without any of them shouting.
# * 1/2 teaspoon of sesame oil. The smallest quantity in the line
#   and the easiest to ruin the bowl with. Sesame oil is perfume,
#   not structure: half a teaspoon lifts the whole bowl's aroma
#   so the first breath over the steam smells like a ramen shop.
#   A full teaspoon and every mouthful tastes of sesame first and
#   dinner second; the dumplings could be filled with anything.
#   If a cook insists on changing one number, this is the one I
#   would beg them to leave alone.
# * 70g of noodles. Deliberately under a standard portion, because
#   the dumplings are already half the meal. At 100g the noodles
#   absorb the broth they were meant to swim in, the bowl eats
#   dry and heavy, and the emulsion you whisked so carefully ends
#   up as a coating on a mound. At 50g the bowl is a snack that
#   sends you back to the kitchen. Seventy grams leaves broth in
#   the bowl at the end, which matters: the last spoonfuls of
#   glossy, chili-flecked liquid are the cook's reward.
# * 2 minutes for the noodles. Thin noodles, hot starchy broth,
#   no margin for daydreaming. A minute longer and they swell,
#   soften past springiness, and thicken the broth toward sludge
#   as they shed their own starch on top of the dumplings'. A
#   minute shorter and the centres stay chalky. Two minutes also
#   happens to be exactly the stage on which the crisping happens
#   in parallel, so the timing is doing choreography as well as
#   cooking.
# * Scallions, unquantified, on top at the end. They are the one
#   fresh, raw, green note in a bowl of cooked, brown, rich
#   things, and their job is aroma and a small sharp bite against
#   the fat. I refused to give them a number because their right
#   amount is a matter of hand and taste in a way salt is not, and
#   because the characters were needed elsewhere. What is not
#   negotiable is their position: last, raw, on top, so the steam
#   wilts them only slightly and they stay a contrast rather than
#   dissolving into the broth.
#
# Alternatives I weighed and rejected, and why:
#
# * A stock cube or instant dashi in the water. Tempting, because
#   it answers the "no real broth" objection head-on. Rejected
#   because it answers it too well: the cube's salt and MSG flatten
#   the soy-chili-sesame balance the quantities are tuned for, and
#   the bowl starts tasting like every instant noodle you have
#   ever had. The starch broth is plainer and more itself.
# * Miso instead of soy. Miso would thicken and enrich, and on a
#   cold night I understand the impulse. But miso needs to be
#   dissolved gently and never boiled hard, it clouds the gloss
#   the recipe uses as its doneness cue, and its fermented depth
#   fights the chili crisp rather than framing it. It also turns
#   a store-cupboard recipe into a shopping list.
# * An egg, soft-boiled or ribboned into the broth. A jammy egg is
#   ramen's favourite jewel, but it demands a second pot, a second
#   timer, and a peeling session, all to add richness to a bowl
#   whose dumplings already supply protein and fat. Egg ribbons
#   are worse: they shred through the emulsion and turn the glossy
#   surface murky. The bowl has a topping. It is dumplings.
# * A splash of black vinegar at the end. I went back and forth on
#   this one longest, because acidity is genuinely the flavour the
#   bowl lacks. Rejected on precision grounds: vinegar is the most
#   taste-dependent quantity in cooking, and any amount I printed
#   would be wrong for half the people who followed it, while
#   "a splash" in a recipe that otherwise counts half-teaspoons
#   would be an abdication. Cooks who want it know where their
#   vinegar lives.
# * Cooking the noodles in fresh water, separately, like a proper
#   ramen shop. This is the purist's strongest card and I concede
#   the principle: noodle water can taste of alkali and dull a
#   delicate broth. But this broth is not delicate, it is built
#   from starch in the first place, and the noodles finishing in
#   it drink the seasoning as they cook. Separate water would cost
#   a second pot and the dish's whole one-pot argument, to protect
#   a subtlety this bowl never claimed.
# * Fresh or homemade dumplings instead of frozen. Better dumplings
#   make a better bowl in almost any other recipe. Here their
#   delicacy works against the method: thin fresh wrappers shed
#   less starch, tear when crisped after boiling, and cook on
#   timings that vary by maker. The recipe's reproducibility rests
#   on the frozen dumpling's industrial consistency. Upgrading the
#   ingredient downgrades the dish, which still surprises me.
# * Butter, corn, or a knob of lard for richness. All three appear
#   in regional ramen and all three would push this bowl from
#   glossy to greasy. The emulsion can hold the chili crisp's oil
#   and the sesame oil; it cannot hold a second fat arriving with
#   its own agenda. Richness here is rationed by what the starch
#   can carry, and the ration is already spent.
# * Specifying the dumpling filling. Pork and chive would be my
#   own choice, but the method runs on the wrapper, not the
#   filling, and printing a filling would exile everyone whose
#   freezer holds chicken, prawn, or vegetable dumplings -- and
#   spend characters doing it. The line trusts the cook's freezer.
#   A one-line recipe that only works for one shopping basket is a
#   worse recipe, however good the basket.
ENTRY = (
    "Boil 6 frozen dumplings in 500ml 6 min, out, crisp bottoms 1 min; "
    "whisk 1 tbsp soy+1 tsp chili crisp+1/2 tsp sesame oil into starchy "
    "broth till glossy, cook 70g noodles 2 min, top dumplings+scallions."
)


def output_file_path():
    """Work out where the finished line should be delivered.

    If the runner names a directory through ``MAKEFUN_OUTPUT_DIR``,
    that instruction wins; otherwise the line goes to the agreed
    ``/output``. The program does not improvise a location beside
    its own source file, because where the entry is collected from
    is the collector's decision, not the recipe's.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Create the destination directory if it is missing, so that a
    # perfectly good line is never failed by an absent folder.
    target = output_file_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)

    # Check the two hard rules before writing anything: the entry
    # must be a single line, and it must fit within 200 characters.
    # Better to fail loudly here than to hand over a file that
    # looks complete and quietly breaks the terms.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 0 < len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"

    # Write the line exactly as it stands -- no title, no framing,
    # and above all no trailing newline. The file should contain
    # the recipe and nothing that could be mistaken for part of it.
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()


# My honest reservations, kept where I can see them:
# First, the recipe silently depends on the dumplings being decent.
# A bag of thin-skinned, sparsely filled dumplings sheds too little
# starch to emulsify and brings too little seasoning to carry its
# half of the bowl, and the whole construction sags into spicy soy
# water with noodles in it. The line has no characters to spare for
# "buy the good bag," so it trusts the cook, and some cooks will be
# let down by their freezer rather than by the method. Second,
# "till glossy" asks the cook to recognise an emulsion by eye. I
# believe the cue is real and learnable -- the surface visibly
# changes from beaded oil to a single shine -- but a first-timer
# has no reference for how glossy is glossy enough, and under-
# whisking is the likeliest way this bowl disappoints. Third, and
# most plainly: this is not ramen in the sense a ramen cook means
# it. There is no tare, no aroma oil made for the purpose, no broth
# with a history. It is a bowl of noodles that borrows ramen's
# pleasures -- gloss, spring, contrast, steam -- and earns them by
# different means. I have made my peace with that, and I would
# rather defend it as an honest weeknight bowl than dress it in
# credentials it does not hold. If I were ever forced to cut, I
# would surrender the scallions before touching the crisping or
# the gloss, because those two are the difference between this
# recipe and merely boiling things in the same water.
