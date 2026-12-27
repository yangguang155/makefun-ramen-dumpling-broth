# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/yangguang155/makefun-ramen-dumpling-broth/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/yangguang155/makefun-ramen-dumpling-broth/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

A single sentence (exactly 200 characters) that cooks a complete bowl
of ramen from a bag of frozen dumplings: the dumplings' own starchy
cooking water becomes the broth, seasoned with soy, chili crisp and
sesame oil whisked in till glossy, noodles cook in it, and the
dumplings come back on top with their bottoms crisped.

Run `python3 main.py`; it writes the line to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default `/output`), one line, no trailing
newline.

Why dumpling water? Because the usual one-line ramen recipe cheats:
it names a broth nobody has on a Tuesday night and spends its
characters on praise. A recipe someone could cook tonight has to
build its broth from what is already in the kitchen, and frozen
dumplings are the most common thing in a freezer that also happens
to season its own cooking water. The starch the wrappers shed is
what lets soy, chili crisp and sesame oil whisk into a glossy
emulsion instead of floating on top — "till glossy" is the visible
check that it worked. The memorable trick is cooking the dumplings
twice: boiled for the broth, then crisped on the bottom for the one
minute the noodles need, so the bowl gets a fried, golden surface
that softens slowly in the soup. Soft on soft is soup; crisp on
slippery is a bowl worth remembering.

## Variants considered

Eight premises were drafted and blind-judged against typical
template entries: a kombu shoyu with sesame oil hidden under the
noodles, miso-butter finished with vinegar, a dan-dan style tossed
noodle, pressure-cooker chicken paitan, leftover chicken soup
rescued with white miso, tomato-egg, soy-milk miso, and this
dumpling-water bowl. The dumpling version won on completeness: it
is the only one whose broth, topping and trick all come from the
same ingredient, with every quantity stated. Five mutations of the
winner (extra detail, compression, a black-vinegar ending, the
crisp-bottom trick, a looser narration) were then blind-judged
again; the crisp-bottom version won because it adds a texture the
other endings only seasoned around.

## Notes

How it runs: `main.py` holds the entry as a single constant and,
when executed, writes it verbatim to `entry.txt` — nothing before
it, nothing after it. Keeping the code this small is deliberate:
the bounty asks for a single sentence, so the program's job is
simply to deliver that sentence intact and get out of the way.
The quantities were argued over (500ml so the starch can gloss,
70g of noodles because six dumplings are already in the bowl,
6 minutes so the wrappers give up their starch without splitting);
the reasoning is recorded in the comments in `main.py`.
