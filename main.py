"""The pitch for the 1 kg high-protein pizza.

One short text making the case for the recipe: what goes
in it, how a whole kilo of pizza still lands a high
protein count, and why it is worth baking.
"""


def pitch():
    """Return the full pizza pitch."""
    # A kilo of pizza that eats like a cheat meal and counts like a meal plan.
    # The pitch is the product: protein first, pizza second, guilt never.
    return (
        "One Kilo of Pizza, 120 Grams of Protein: The High-Protein Pizza Pitch\n"
        "\n"
        "What goes in: 1 kg of dough built on 500 g high-protein flour, 200 g Greek "
        "yoghurt and 10 g yeast; topped with 300 g chicken breast, 150 g low-fat "
        "mozzarella, 200 g tomato sauce, and a handful of spinach.\n"
        "How the maths works: the flour and yoghurt dough alone carries about 60 g "
        "of protein, the chicken adds 65 g, and the cheese brings the total to "
        "roughly 120 g across the whole kilo — about 30 g per quarter, the size of "
        "a normal meal, for around 450 calories a slice of the pie.\n"
        "Why bake it: it is pizza night without the trade-off. The crust stays "
        "chewy, the toppings stay generous, and the protein does the quiet work of "
        "keeping you full, so one kilo feeds four people or one very happy lifter."
    )


def main():
    """Print the pitch."""
    print(pitch())


if __name__ == "__main__":
    main()
