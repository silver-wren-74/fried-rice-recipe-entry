#!/usr/bin/env python3
"""Write the Seriously Upgraded Fried Rice recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Kecap-Caramel Fried Rice

Rice: 400g cold day-old jasmine rice, broken up.
Sauce: 1 tbsp kecap manis, 1 tbsp soy, 1 tsp fish sauce, pinch white pepper.
Protein: 100g lap cheong, sliced; 100g shrimp.
Veg: 80g charred corn, 2 scallions.
Egg: 2 eggs, beaten, salted.
Aromatics: 3 garlic cloves, minced; 1 tbsp ginger; 2 tbsp butter; 1 tsp chilli oil.

1. Brown butter on high heat, 60 sec, until nutty. Fry garlic and ginger 20 sec.
2. Add lap cheong and shrimp; cook 2 min until pink.
3. Push aside; scramble eggs 30 sec into ribbons.
4. Add rice, press flat, leave 60 sec to char. Toss, drizzle sauce round the edge to caramelise, toss 2 min.
5. Fold in corn and onions, toss 30 sec, add chilli oil.

Variations: (1) Bacon + peas for lap cheong. (2) Veggie: smoked tofu + mushrooms, extra butter.

Tips: (1) Cold day-old rice: grains stay separate. (2) Don't stir the first minute — wok contact makes the smoky char. (3) Sauce round the edge, never on the rice, or grains steam soggy.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
