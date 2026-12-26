"""One-line grilled cheese recipe entry for make.fun.

Design notes behind the single line:
- Mayo spread edge-to-edge on the outside of the sourdough browns evenly
  and crisps better than butter at low heat.
- A cold pan on low, 4 minutes per side, gives the thick cheese filling
  time to melt through before the bread over-browns.
- The lid for the first 3 minutes traps steam so the centre melts.
- Cheese deliberately spilling over the edges crisps in the pan into a
  lacy frico skirt around the sandwich.
- Resting 1 minute lets the molten cheese set so it does not flood out
  on the first bite.
"""

import os

RECIPE = (
    "Mayo two sourdough slices outside edge-to-edge, add 2oz each sharp "
    "cheddar/mozzarella spilling over edges, cold pan on low 4 min/side, "
    "lid first 3 min, till spill crisps to frico skirt, rest 1 min."
)


def main():
    assert len(RECIPE) <= 200, "recipe must fit in 200 characters"
    assert "\n" not in RECIPE, "recipe must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
