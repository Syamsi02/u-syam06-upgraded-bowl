"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe for one single pack
to /output/entry.txt and prints it. Python standard library only.
"""

import os

RECIPE = """ONE PACK, ONE UPGRADED BOWL

One pack instant noodles.
Broth: 500 ml water, 1 tsp soy, 1 tsp peanut butter, 1 garlic clove, 1/2 tsp chilli.
Protein: 80 g chicken thigh. Veg: 60 g cabbage, 40 g spring onion, 30 g carrot. Egg: 1. Toppings: 1 tsp sesame, 1 tsp chilli oil, 1 lime.
"""

STEPS = """1. Boil water on high; stir in seasoning, soy, garlic, chilli, peanut butter; simmer 1 min.
2. Add chicken; simmer medium 3 min.
3. Add noodles; cook medium-high 2 min. Add cabbage, carrot last 1 min.
4. Crack in egg, cover, cook low 2 min; white set, yolk runny.
5. Off heat, add sesame oil, rest 1 min. Top with spring onion, sesame, chilli oil, lime.

Variations: (1) Creamy mushroom: 80 g mushrooms for chicken, 2 tbsp cream at step 5. (2) Spicy tuna: 80 g drained tinned tuna, at step 3.

Tips: (1) Undercook noodles 1 min; hot broth finishes them, keeping them springy, not soggy. (2) Balance salt with lime; pinch of sugar if broth tastes flat. (3) Serve at once; standing noodles soak up broth and go soft.
"""

TEXT = (RECIPE + "\n" + STEPS).strip() + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT, end="")


if __name__ == "__main__":
    main()
