import os

ENTRY = """CRISPY POTATO-CHEDDAR HASH | 1 skillet · 14 min · serves 1
Need (9): potato 300g, onion 80g, frozen peas 60g, cheddar 50g, egg 50g (1), oil 15g, butter 10g, smoked paprika 2g, salt 3g.
Ratio: potato:onion:peas:cheddar = 30:8:6:5; fat 25g = 8% of potato.
1) Dice potato 8mm, slice onion. Medium-high skillet + oil; potato one layer, lid on 4 min to steam-tender.
2) Lid off, add onion, butter, paprika, salt. Press flat; leave untouched 5 min for deep-gold crust.
3) Scatter peas, make a well, crack in egg; lid 2 min: set white, runny yolk.
4) Cheddar over top, half touching bare pan at edges. Rest 1 min off heat; eat from skillet.
Audit: 570g in = ~500g hash + 70g steam lost.
Pro tip: edge cheese fries into salty frico lace, centre stays molten; still contact, not stirring, builds the crust."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
