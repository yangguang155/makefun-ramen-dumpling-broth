"""Kitchen notebook, fourth pass.

The trick is not wasting the dumpling water. Boiled wrappers
leave it cloudy and a bit thick. Whisk oil into plain water and
it just floats. Whisk it into this and it stays mixed, shiny,
and clings to the noodles. That shine is the test: if you can
still see separate red beads, keep whisking.

Crisp bottoms are there because everything else is soft. One
minute in a hot pan, flat side down, while the noodles cook.
They go back on top, so the top stays crisp and the underside
soaks up broth. Without that, it's a decent bowl that gets
boring halfway through.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Entry:
    line: str
    limit: int = 200


# Why these amounts, from cooking it rather than theorising:
# 6 dumplings — enough to cloud the water and feel like a meal;
#   3 looks lost, 10 crowds the pan and tears when you lift them.
# 500ml — one bowl. Less and the noodles drink it dry; more and
#   the starch gets too thin to hold the oil together.
# 6 min — frozen centres need it, and the wrappers need it to
#   thicken the water. Longer and they split.
# 1 min crisping — golden, not hard. Two minutes and they stay
#   chewy-hard even after sitting in broth.
# 1 tbsp soy — all the salt there is. A teaspoon tastes washed
#   out; two drown whatever the dumplings are filled with.
# 1 tsp chili crisp — heat, oil, and crunchy bits in one spoon.
#   Double it and the extra oil breaks the shine.
# 1/2 tsp sesame oil — enough to smell. A whole teaspoon and
#   the whole bowl just tastes of sesame.
# 70g noodles, 2 min — less than a full portion because the
#   dumplings are half the meal. More noodles soak up the broth
#   you just made; longer and they go slack and thicken it.
# Scallions, no amount — a handful, raw, last. They cut the fat.
#   Weighing them would be silly and the characters cost too much.
#
# Things I tried in my head and dropped:
# Stock cube — makes it taste like instant noodles and adds salt
#   the soy already covers. The plain starchy water is cleaner.
# Miso — clouds the shine you are meant to judge by, and argues
#   with the chili crisp.
# Egg — another pot, another timer, for richness the dumplings
#   already bring. Egg ribbons also wreck the glossy surface.
# Black vinegar — I wanted the sharpness, but nobody agrees on
#   how much, and "a splash" next to half-teaspoons is cheating.
# Fresh dumplings — nicer on their own, worse here. Thin skins
#   give less starch, tear after boiling, and cook unevenly.
#   Frozen ones behave the same every time, which a one-line
#   recipe needs.
# Butter or lard — the starchy water can only hold so much fat,
#   and the chili crisp plus sesame already use that budget.
# Naming a filling — the method works off the wrapper. Saying
#   pork-and-chive locks out everyone with chicken or veg ones.
#
# Honest weak spots: cheap thin-skinned dumplings give weak,
# watery broth and there is no room in the line to warn you.
# "Till glossy" also takes one try to learn. And no, it is not
# proper ramen. It is a weeknight bowl that borrows the good
# parts — shine, springy noodles, something crisp on top.
ENTRY = Entry(
    line=(
        "Boil 6 frozen dumplings in 500ml 6 min, out, crisp bottoms 1 min; "
        "whisk 1 tbsp soy+1 tsp chili crisp+1/2 tsp sesame oil into starchy "
        "broth till glossy, cook 70g noodles 2 min, top dumplings+scallions."
    )
)


def validate(entry: Entry) -> None:
    assert "\n" not in entry.line and "\r" not in entry.line, "entry must be one line"
    assert 0 < len(entry.line) <= entry.limit, (
        f"entry is {len(entry.line)} chars, limit is {entry.limit}"
    )


def deliver(entry: Entry) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Exactly the line: no title, no trailing newline.
    target.write_text(entry.line, encoding="utf-8")
    return target


def main() -> int:
    validate(ENTRY)
    deliver(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
