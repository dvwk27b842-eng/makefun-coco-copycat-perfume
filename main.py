import os

LINE = """Lychee at Dawn — a Coco Mademoiselle-inspired 10 ml spray. Twist: citrus goes in last, so it stays sparkling.

You need: 10 ml spray bottle, dropper, small glass.
1. Base in bottle: patchouli 2 drops, vetiver 1, vanilla 3, white musk fragrance oil 2.
2. Heart: May rose 4, jasmine 4, lychee fragrance oil 3.
3. Add 8.5 ml perfumer's alcohol (or plain high-proof vodka); swirl.
4. Top last: Sicilian orange 6, bergamot (bergaptene-free) 5. Cap, shake 20 seconds. Total: 30 drops (~1.5 ml) + 8.5 ml alcohol = 10 ml, about 15% strength.
5. Rest 48 hours in a dark cupboard, shaking daily; wear from day 3.

Orange-bergamot sparkles, rose-jasmine-lychee blooms, warm patchouli-vetiver-vanilla-musk lingers. Patch-test inner elbow 24 hours; keep from flame/eyes; stop if it irritates."""

# Gate guard: the entry must be 1-800 characters and not only whitespace.
assert LINE.strip() and 1 <= len(LINE) <= 800, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
print(LINE)
print(len(LINE))
