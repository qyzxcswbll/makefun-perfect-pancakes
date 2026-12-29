# Ratio first: thick batter (more flour than liquid) makes tall pancakes.
# Soda needs acid, so buttermilk does double duty for lift and tang.
# Resting hydrates flour; bubbles that stay open signal the flip.
import os

LINE = (
    "Mix 1 cup flour with 3/4 cup buttermilk, 1 tsp baking powder, "
    "1/2 tsp soda, egg and salt, rest 10 min, cook medium-low in butter, "
    "flip when bubbles pop and stay open, and never press—let it puff."
)

print(LINE)
for d in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
    if d:
        try:
            with open(os.path.join(d, "entry.txt"), "w") as f:
                f.write(LINE + "\n")
        except OSError:
            pass
