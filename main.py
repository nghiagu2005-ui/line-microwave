# Entry program for the Microwave's Best Excuse bounty: writes the
# line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = "I'm not broken, I'm doing intermittent fasting for your leftovers. The spinning is cardio. The cold spot in the middle is not a flaw, it's a feature - chefs call it 'texture'."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
