import os

ENTRY = """Paris Morning — a homemade perfume inspired by Coco Mademoiselle (not a copy).
You need: a 10 ml spray bottle, plain vodka, and fragrance/essential oils.
The trick: build it backwards, base first, so the heavy notes dissolve and the citrus stays bright.
1. Pour 4 ml vodka into the bottle. Add the base: patchouli 5 drops, white musk 4, vanilla 3, vetiver 2. Swirl.
2. Add the heart: May rose 5 drops, jasmine 4, lychee 3. Swirl again.
3. Add the top last: Sicilian orange 6 drops, bergamot 5.
4. Top up with vodka to 10 ml, cap, shake 20 seconds. Rest overnight in a dark cupboard — no long maceration.
5. Patch-test on your inner elbow first; if it feels fine, spray wrists and neck, don't rub.
Bright orange first, rose-jasmine heart, warm patchouli-musk dry-down."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
