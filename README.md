# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/yangguang155/makefun-ramen-dumpling-broth/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/yangguang155/makefun-ramen-dumpling-broth/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

This entry uses exactly 200 characters to turn a bag of frozen
dumplings into a complete bowl of ramen. Instead of discarding the
water after the dumplings boil, the recipe seasons that starchy
liquid with soy, chili crisp, and sesame oil; cooks the noodles in
it; and finishes the bowl with the dumplings, their bases browned,
plus scallions.

Run `python3 main.py`. It writes the sentence to `entry.txt` under
`$MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset), as
one line with no trailing newline.

## Why this construction

The editorial problem was not finding flavours that belong in
ramen; it was avoiding a broth that the reader would need to have
prepared in advance. Dumpling cooking water solves that problem
from inside the recipe. The wrappers give the liquid body, while
traces of filling fat and seasoning give it a starting flavour.
Once soy, chili crisp, and sesame oil are whisked through it, the
starch helps disperse the oils instead of leaving them pooled on
the surface. The sheen described in the line is therefore more
than decoration: it tells the cook when the broth has come
together.

Browning the dumplings is the other decision I would defend.
Returning them to the soup straight from boiling would make the
topping and noodles texturally alike. A crisp base gives the first
bite resistance, then softens as it sits in the broth. The timing
also matters: the browning minute fits alongside the noodle stage,
so the contrast does not turn a quick bowl into a project.

The quantities are balanced around reuse. Six dumplings provide
both a substantial topping and enough wrapper starch for 500ml of
water. Seventy grams of noodles is intentionally modest because
the dumplings are not a garnish. Soy is measured in a tablespoon
because it seasons the whole bowl; chili crisp and sesame oil are
kept to a teaspoon and half a teaspoon respectively so their heat
and aroma do not bury the flavour already in the cooking liquid.

Several tempting additions were left out. An egg would require
another timing decision, vinegar would need careful balancing,
and specifying a dumpling filling would narrow the recipe without
changing its method. Scallions carry no quantity because they are
a garnish judged by eye. Those cuts preserve characters for the
ratios and sequence that determine whether the bowl works.

## Alternatives considered

Eight premises were drafted and blind-judged against typical
template entries: kombu shoyu with sesame oil concealed beneath
the noodles, miso-butter sharpened with vinegar, dan-dan-style
tossed noodles, pressure-cooker chicken paitan, leftover chicken
soup revived with white miso, tomato-egg, soy-milk miso, and the
dumpling-water bowl. The last was selected because one ingredient
supplies its broth base, topping, and central idea while every
structural quantity remains explicit.

Five revisions of that winner were then compared blind: added
detail, tighter compression, a black-vinegar finish, the
crisp-bottom treatment, and a looser narrative version. The
browned-dumpling revision prevailed because it changed the eating
experience, not merely the seasoning.

## Implementation notes

`main.py` stores the recipe as one constant, checks that it is a
single line of no more than 200 characters, and writes it verbatim.
The surrounding comments record the reasoning behind the ratios,
the order of operations, and the ingredients that were cut. The
program adds no heading, explanation, or final newline to the
output; the sentence is the deliverable.
