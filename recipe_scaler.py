"""
RecipeScaler - Smart Recipe Scaling Calculator
PLAIN PYTHON VERSION - No Streamlit needed.

Run it in any normal Python compiler:
    python app_no_streamlit.py
Or just press the Run button in VS Code / IDLE / PyCharm.

No pip install is needed. This file uses only built-in Python.

What it does:
1. Takes a recipe for a certain number of people (servings).
2. Works out a scale factor: desired servings / original servings.
3. Multiplies every ingredient by that factor.
4. Rounds the answer sensibly and converts 1000 g to kg,
   and 1000 ml to litres, so the result is easy to cook with.
"""

# ------------------------------------------------------------------
# Data: sample recipes
# Each ingredient is a dictionary with quantity, unit and name.
# ------------------------------------------------------------------
SAMPLE_RECIPES = {
    "Pancakes": [
        {"quantity": 200, "unit": "g", "name": "flour"},
        {"quantity": 300, "unit": "ml", "name": "milk"},
        {"quantity": 2, "unit": "pcs", "name": "eggs"},
        {"quantity": 1, "unit": "tbsp", "name": "sugar"},
        {"quantity": 50, "unit": "g", "name": "butter"},
    ],
    "Chicken Karahi": [
        {"quantity": 1000, "unit": "g", "name": "chicken"},
        {"quantity": 500, "unit": "g", "name": "tomatoes"},
        {"quantity": 4, "unit": "pcs", "name": "onions"},
        {"quantity": 100, "unit": "ml", "name": "oil"},
        {"quantity": 2, "unit": "tbsp", "name": "ginger garlic paste"},
    ],
    "Vegetable Biryani": [
        {"quantity": 500, "unit": "g", "name": "basmati rice"},
        {"quantity": 400, "unit": "g", "name": "mixed vegetables"},
        {"quantity": 3, "unit": "pcs", "name": "onions"},
        {"quantity": 200, "unit": "ml", "name": "yogurt"},
        {"quantity": 2, "unit": "tsp", "name": "biryani masala"},
    ],
}

ALLOWED_UNITS = ["g", "kg", "ml", "l", "pcs", "tbsp", "tsp", "cup"]
COUNT_UNITS = ["pcs"]  # counted items, like eggs, round to whole numbers


# ------------------------------------------------------------------
# Core logic - same maths as the Streamlit version
# ------------------------------------------------------------------
def calculate_scale_factor(original_servings, desired_servings):
    """Return desired / original. Example: 10 / 4 = 2.5."""
    if original_servings <= 0:
        raise ValueError("Original servings must be greater than 0.")
    if desired_servings <= 0:
        raise ValueError("Desired servings must be greater than 0.")
    return desired_servings / original_servings


def smart_round(quantity, unit):
    """Round sensibly for cooking."""
    if unit in COUNT_UNITS:
        return round(quantity)
    return round(quantity, 1)


def convert_unit(quantity, unit):
    """Convert to a friendlier unit when it is large or small."""
    if unit == "g" and quantity >= 1000:
        return quantity / 1000, "kg"
    if unit == "ml" and quantity >= 1000:
        return quantity / 1000, "l"
    if unit == "kg" and quantity < 1:
        return quantity * 1000, "g"
    if unit == "l" and quantity < 1:
        return quantity * 1000, "ml"
    return quantity, unit


def format_quantity(quantity):
    """Turn 500.0 into '500' and 2.5 into '2.5' for display."""
    if quantity == int(quantity):
        return str(int(quantity))
    text = f"{quantity:.1f}"
    return text.rstrip("0").rstrip(".")


def parse_ingredient_line(line):
    """Parse one line like '500 g flour' into an ingredient."""
    parts = line.strip().split(maxsplit=2)
    if len(parts) < 3:
        raise ValueError(
            f"'{line}' is incomplete. Use: quantity unit name, "
            "for example: 500 g flour"
        )
    quantity_text, unit, name = parts
    try:
        quantity = float(quantity_text)
    except ValueError:
        raise ValueError(f"'{quantity_text}' is not a number in: '{line}'")
    if quantity <= 0:
        raise ValueError(f"Quantity must be greater than 0 in: '{line}'")
    unit = unit.lower()
    if unit not in ALLOWED_UNITS:
        raise ValueError(
            f"Unit '{unit}' is not supported. Use one of: {', '.join(ALLOWED_UNITS)}"
        )
    return {"quantity": quantity, "unit": unit, "name": name.strip()}


def scale_recipe(ingredients, scale_factor):
    """Scale every ingredient and return a new list with results."""
    scaled = []
    for item in ingredients:
        raw = item["quantity"] * scale_factor
        rounded = smart_round(raw, item["unit"])
        final_quantity, final_unit = convert_unit(rounded, item["unit"])
        scaled.append(
            {
                "name": item["name"],
                "original": f"{format_quantity(item['quantity'])} {item['unit']}",
                "scaled": f"{format_quantity(final_quantity)} {final_unit}",
            }
        )
    return scaled


def recipe_to_text(recipe_name, original, desired, factor, scaled):
    """Build a plain-text version of the result for saving to a file."""
    lines = [
        f"{recipe_name} - Scaled Recipe",
        f"Original servings: {original}",
        f"Desired servings: {desired}",
        f"Scale factor: {factor:.2f}",
        "",
        "Shopping list:",
    ]
    for item in scaled:
        lines.append(f"- {item['scaled']} {item['name']}")
    return "\n".join(lines)


# ------------------------------------------------------------------
# Console input helpers - ask again instead of crashing
# ------------------------------------------------------------------
def get_int(prompt):
    """Ask for a whole number from 1 to 100, and ask again if wrong."""
    while True:
        try:
            value = int(input(prompt))
            if value < 1 or value > 100:
                print("Please enter a number from 1 to 100.")
                continue
            return value
        except ValueError:
            print("That is not a number. Please try again.")


def get_choice(prompt, valid_choices):
    """Ask for a menu choice, and ask again if it is not in the list."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print(f"Please choose one of: {', '.join(valid_choices)}")


# ------------------------------------------------------------------
# Main program - console version, no Streamlit
# ------------------------------------------------------------------
def main():
    print("=" * 50)
    print("RecipeScaler - Smart Recipe Scaling Calculator")
    print("=" * 50)

    while True:
        print("\n1. Choose a sample recipe")
        print("2. Write my own recipe")
        print("3. Exit")
        choice = get_choice("Choose 1, 2 or 3: ", ["1", "2", "3"])

        if choice == "3":
            print("Thank you! Happy cooking!")
            break

        if choice == "1":
            names = list(SAMPLE_RECIPES.keys())
            print("\nSample recipes:")
            for i, name in enumerate(names, start=1):
                print(f"{i}. {name}")
            number = get_int("Choose a recipe number: ")
            while number < 1 or number > len(names):
                print(f"Please choose 1 to {len(names)}.")
                number = get_int("Choose a recipe number: ")
            recipe_name = names[number - 1]
            ingredients = list(SAMPLE_RECIPES[recipe_name])
        else:
            recipe_name = input("Recipe name: ").strip() or "My Recipe"
            print("Write one ingredient per line, like: 500 g flour")
            print(f"Allowed units: {', '.join(ALLOWED_UNITS)}")
            print("Press Enter on an empty line when you are done.")
            ingredients = []
            while True:
                line = input("Ingredient: ").strip()
                if line == "":
                    break
                try:
                    ingredients.append(parse_ingredient_line(line))
                except ValueError as error:
                    print(f"Error: {error}  Please try that line again.")
            if not ingredients:
                print("No ingredients entered. Please try again.")
                continue

        print("\nOriginal ingredients:")
        for item in ingredients:
            print(f"- {format_quantity(item['quantity'])} {item['unit']} {item['name']}")

        original = get_int("Original servings: ")
        desired = get_int("Desired servings: ")

        factor = calculate_scale_factor(original, desired)
        scaled = scale_recipe(ingredients, factor)

        print(f"\nScale factor: {factor:.2f}  ( {desired} / {original} )")
        print(f"Original servings: {original} | Desired servings: {desired}")
        print("\nScaled recipe:")
        print(f"{'Ingredient':<25} {'Original':<15} {'Scaled':<15}")
        print("-" * 55)
        for item in scaled:
            print(f"{item['name']:<25} {item['original']:<15} {item['scaled']:<15}")

        print("\nShopping list:")
        for item in scaled:
            print(f"[ ] {item['scaled']} {item['name']}")

        save = input("\nSave this to scaled_recipe.txt? (y/n): ").strip().lower()
        if save == "y":
            text = recipe_to_text(recipe_name, original, desired, factor, scaled)
            with open("scaled_recipe.txt", "w", encoding="utf-8") as file:
                file.write(text)
            print("Saved to scaled_recipe.txt in the same folder as this file.")

        again = input("\nScale another recipe? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you! Happy cooking!")
            break


if __name__ == "__main__":
    main()
