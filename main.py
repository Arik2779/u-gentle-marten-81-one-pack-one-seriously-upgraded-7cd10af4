#!/usr/bin/env python3
"""Write the upgraded instant noodle recipe to /output/entry.txt.

Deterministic: the recipe is a fixed constant, no randomness, no clock,
no network. Two runs produce byte-identical output.
"""

import os

RECIPE = """ONE PACK, ONE UPGRADED BOWL

1 pack instant noodles + its seasoning. Broth boost: 1 tsp miso, 1 tsp peanut butter, 1 tsp toasted sesame oil, 1 tsp vinegar, 1/2 tsp chilli crisp. Protein: 60 g chicken thigh. Vegetables: 40 g cabbage, 30 g mushrooms. Egg: 1 egg. Toppings: 1 spring onion, 1 tsp sesame seeds.

1. Boil 500 ml water on high, add noodles, cook 2 min.
2. Turn to medium; add seasoning, miso, peanut butter, chicken; simmer 2 min.
3. Add cabbage, mushrooms; cook 1 min.
4. Crack in egg, cover, 1 min on low; turn off heat.
5. Rest 30 sec; stir in sesame oil, vinegar, chilli crisp; top with spring onion, sesame seeds.

Variations: (a) tofu: 60 g firm tofu instead of chicken, plus 1 tsp gochujang. (b) curry: swap miso for 1 tsp curry paste, finish with lime.

Tips: 1) Cook noodles in the broth so they taste seasoned. 2) Add the egg last on low heat so the yolk stays runny and enriches the broth. 3) Serve at once, broth just covering the noodles, so they stay springy, not soggy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
