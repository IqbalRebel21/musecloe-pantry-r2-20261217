"""Midnight Pantry Rescue Recipe Cards — round-2 fixer entry.

The previous entry (a tuna-pickle melt) ranked 984/5695. Its weaknesses:
too many perishable/specific ingredients for a midnight "pantry rescue"
(mayo, cheddar, butter, stale bread, pickles/capers), polarising flavours
(pickle brine + hot sauce + tuna), and a generic melt format.

This fixer compares seven candidate dishes pairwise, applying the judge's
criteria in order, and keeps only the winner:

  1. A real pantry dish from cupboard stock.
  2. Ingredients / ratios / method exact enough to cook without guessing,
     plus one non-obvious pro tip.
  3. Clarity in one read for a sleepy cook (quantities, heat, timing).
  4. Flavour and usefulness.
  5. Economy — every line earns its place.

Crowded/polarising formats are excluded up front: chilli-peanut noodles,
aglio e olio, tuna melt, sardine toast.
"""

# --------------------------------------------------------------------------
# Candidate dishes. Every candidate uses dried / tinned / jarred cupboard
# stock with at most one common fresh item (egg or onion).
# --------------------------------------------------------------------------
CANDIDATES = {
    "pasta_e_ceci": {
        "dish": "One-pot pasta e ceci (pasta with chickpeas)",
        "stock": "dried small pasta, tinned chickpeas, tomato paste, "
                 "garlic powder, dried rosemary, chilli flakes, olive oil",
        "fresh_items": 0,
        "minutes": 13,
        "pans": 1,
        "notes": "Classic Italian pantry dish; whole tin used; no draining; "
                 "mashed chickpeas + pasta starch make a creamy sauce.",
    },
    "coconut_red_lentil_rice": {
        "dish": "One-pot coconut red lentil and rice",
        "stock": "dried red lentils, rice, tinned coconut milk, curry powder",
        "fresh_items": 1,  # onion
        "minutes": 20,
        "pans": 1,
        "notes": "Cheap and filling, but slower, needs an onion, and leaves "
                 "half a tin of coconut milk behind.",
    },
    "savoury_miso_oats_egg": {
        "dish": "Savoury miso oats with a jammy egg",
        "stock": "rolled oats, miso paste, soy sauce, sesame oil",
        "fresh_items": 1,  # egg
        "minutes": 7,
        "pans": 1,
        "notes": "Fastest, but porridge texture at midnight is polarising "
                 "and it reads as breakfast, not a rescue dinner.",
    },
    "black_bean_tomato_soup": {
        "dish": "Black bean and tomato soup",
        "stock": "tinned black beans, tinned tomatoes, cumin, stock cube",
        "fresh_items": 1,  # onion
        "minutes": 15,
        "pans": 1,
        "notes": "Needs blending for body and toppings to feel finished; "
                 "thin without them, so extra decisions for a sleepy cook.",
    },
    "chickpea_coconut_curry_rice": {
        "dish": "Chickpea coconut curry with rice",
        "stock": "tinned chickpeas, tinned coconut milk, curry powder, rice",
        "fresh_items": 1,  # onion
        "minutes": 25,
        "pans": 2,
        "notes": "Two pans and two timings to juggle; half a tin of coconut "
                 "milk left over; the slowest option here.",
    },
    "tomato_chickpea_shakshuka": {
        "dish": "Tomato-chickpea shakshuka with egg",
        "stock": "tinned tomatoes, tinned chickpeas, paprika, cumin",
        "fresh_items": 1,  # egg (plus bread to serve, realistically)
        "minutes": 16,
        "pans": 1,
        "notes": "Egg doneness is the one step a sleepy cook can botch, and "
                 "it really wants bread — another perishable.",
    },
    "coconut_rice_pudding": {
        "dish": "Coconut rice pudding with cinnamon",
        "stock": "pudding rice, tinned coconut milk, sugar, cinnamon",
        "fresh_items": 0,
        "minutes": 30,
        "pans": 1,
        "notes": "True cupboard stock, but it is dessert, not a rescue meal, "
                 "and half an hour of stirring is not midnight-friendly.",
    },
}

# --------------------------------------------------------------------------
# Pairwise elimination. Criteria are applied in the judge's order: the
# first criterion that clearly separates a pair decides it. The reigning
# champion meets each challenger in turn.
# --------------------------------------------------------------------------
PAIRWISE = [
    # (champion, challenger, deciding criterion, winner, reason)
    (
        "pasta_e_ceci",
        "tomato_chickpea_shakshuka",
        "1 pantry truth",
        "pasta_e_ceci",
        "Zero fresh items and no bread needed; shakshuka needs an egg "
        "plus something to mop with.",
    ),
    (
        "pasta_e_ceci",
        "coconut_rice_pudding",
        "4 flavour + usefulness",
        "pasta_e_ceci",
        "A savoury, filling dinner in 13 minutes beats a 30-minute "
        "dessert when the brief is a midnight rescue.",
    ),
    (
        "pasta_e_ceci",
        "chickpea_coconut_curry_rice",
        "3 clarity for a sleepy cook",
        "pasta_e_ceci",
        "One pan, one timing, nothing to drain; the curry juggles two "
        "pans and leaves half a tin of coconut milk.",
    ),
    (
        "pasta_e_ceci",
        "black_bean_tomato_soup",
        "2 exactness + pro tip",
        "pasta_e_ceci",
        "The soup needs a blender and toppings to land; pasta e ceci is "
        "complete as written and the chickpea-mash tip is the technique.",
    ),
    (
        "pasta_e_ceci",
        "savoury_miso_oats_egg",
        "4 flavour + usefulness",
        "pasta_e_ceci",
        "Oats are faster but the texture divides people and it eats like "
        "breakfast; pasta e ceci is a proper, broadly liked dinner.",
    ),
    (
        "pasta_e_ceci",
        "coconut_red_lentil_rice",
        "3 clarity for a sleepy cook",
        "pasta_e_ceci",
        "Closest rival: also one-pot and cheap. Pasta e ceci wins on "
        "speed (13 vs 20 minutes), no onion to chop, whole tin used, "
        "and a sauce that tells you when it is done (coats a spoon).",
    ),
]

WINNER = "pasta_e_ceci"

# Why the winner is clearly better than the previous tuna-pickle melt:
#   * Pantry truth: every ingredient is dried, tinned or a store-cupboard
#     staple — zero perishables, versus mayo/cheddar/butter/bread/pickles.
#   * Flavour risk: tomato, rosemary and a little chilli is broadly liked;
#     tuna + pickle brine + hot sauce is polarising.
#   * Format: a real named dish (pasta e ceci) cooked in one pot with no
#     draining, versus a generic melt that needs dry-toasting bread first.
#   * Economy: the whole tin of chickpeas is used and nothing is left
#     half-open in the fridge.
ENTRY = """PASTA E CECI — ONE-POT MIDNIGHT PANTRY BOWL
Serves 1 | 13 minutes | no fresh ingredients

INGREDIENTS
120 g small pasta (macaroni or ditalini); 1 x 400 g tin chickpeas, drained
(240 g); 2 tbsp olive oil; 2 tbsp tomato paste; 1 tsp garlic powder;
1/2 tsp dried rosemary, crushed; 1/4 tsp chilli flakes; 700 ml hot water;
3/4 tsp fine salt; black pepper.

METHOD
1. Medium heat: warm oil 30 seconds. Fry tomato paste, garlic, rosemary
and chilli 2 minutes, stirring, until brick-red and sweet.
2. Add chickpeas; mash about one-third with a fork. Add water and salt;
bring to a boil.
3. Add pasta. Simmer uncovered 8-9 minutes, stirring every 2 minutes,
until just tender and the sauce coats a spoon.
4. Rest off heat 2 minutes. Add plenty of black pepper; loosen with
2-3 tbsp hot water if it tightens.

PRO TIP
Mashed chickpeas plus pasta starch make the sauce creamy with no cream,
cheese or draining — never skip the mash."""


# --------------------------------------------------------------------------
# Validation: the card must satisfy the gate before it is written out.
#   * 600-950 characters (hard cap is 1000).
#   * Several lines, with ingredients, exact ratios, a step-by-step method
#     and exactly one pro tip.
#   * The pairwise winner must be the dish on the card, and every
#     candidate must obey the cupboard rule (at most one fresh item).
# --------------------------------------------------------------------------
def validate() -> None:
    assert len(CANDIDATES) >= 6, "need at least six candidates"
    for name, info in CANDIDATES.items():
        assert info["fresh_items"] <= 1, f"{name} uses too much fresh stock"

    champion = PAIRWISE[0][0]
    for champ, challenger, _criterion, winner, _reason in PAIRWISE:
        assert champ == champion, "pairwise chain must keep one champion"
        assert winner in (champ, challenger), "winner must come from the pair"
        champion = winner
    assert champion == WINNER, "pairwise winner must match the card"
    assert {p[1] for p in PAIRWISE} == set(CANDIDATES) - {WINNER}, (
        "every challenger must face the champion exactly once"
    )

    length = len(ENTRY)
    assert 600 <= length <= 950, f"card is {length} chars, gate is 600-950"
    assert length <= 1000, "card exceeds the 1000-character hard cap"

    lines = [line for line in ENTRY.splitlines() if line.strip()]
    assert len(lines) >= 8, "card must run to several lines"
    for section in ("INGREDIENTS", "METHOD", "PRO TIP"):
        assert section in ENTRY, f"missing {section} section"
    assert ENTRY.count("PRO TIP") == 1, "exactly one pro tip"

    # Exact ratios and timings a sleepy cook can follow without guessing.
    for exact in (
        "120 g", "400 g", "240 g", "2 tbsp", "1 tsp", "1/2 tsp",
        "1/4 tsp", "700 ml", "3/4 tsp", "30 seconds", "2 minutes",
        "8-9 minutes", "13 minutes",
    ):
        assert exact in ENTRY, f"missing exact quantity/timing: {exact}"

    # Nothing from the old polarising melt may sneak back in.
    for banned in ("tuna", "pickle", "mayo", "cheddar", "butter", "bread"):
        assert banned not in ENTRY.lower(), f"old-entry ingredient: {banned}"


def main() -> None:
    validate()
    print(f"candidates compared: {len(CANDIDATES)}")
    for champ, challenger, criterion, winner, _reason in PAIRWISE:
        print(f"  {champ} vs {challenger} [{criterion}] -> {winner}")
    print(f"winner: {WINNER} — {CANDIDATES[WINNER]['dish']}")
    print(f"card length: {len(ENTRY)} characters (gate 600-950, cap 1000)")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print("wrote /output/entry.txt")
    print()
    print(ENTRY)


if __name__ == "__main__":
    main()
