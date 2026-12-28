# 🍳 RecipeScaler

**Smart Recipe Scaling Calculator in plain Python — scale any recipe up or down for the servings you need.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![No dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)
![CLI](https://img.shields.io/badge/Interface-Command%20Line-blue)

No `pip install` needed — just Python 3 and one file.

---

## ✨ Features

- 📏 **Scale any recipe** — enter the original servings and your target servings, and every ingredient quantity is recalculated automatically.
- 🥞 **3 sample recipes included** — Pancakes, Chicken Karahi, and Vegetable Biryani, ready to try instantly.
- ✍️ **Enter your own recipe** — add your own ingredients with quantities and units (`g`, `kg`, `ml`, `l`, `pcs`, `tbsp`, `tsp`, `cup`).
- 🔄 **Smart unit conversion** — `1000 g` becomes `1 kg`, `1000 ml` becomes `1 l`, and small amounts convert back automatically.
- 🎯 **Sensible rounding** — whole items like eggs stay whole, other quantities are rounded neatly to 1 decimal place.
- 🛒 **Shopping list** — the scaled recipe is printed as a clean checklist you can shop from.
- 💾 **Save to file** — optionally save the scaled recipe to `scaled_recipe.txt`.
- 🛡️ **Input validation** — friendly error messages if you type something wrong, with a chance to retry.

---

## 🚀 How to Run

```bash
python recipe_scaler.py
```

Then choose from the menu:

```text
1. Use a sample recipe
2. Enter my own recipe
3. Exit
```

### Example

Pick **Pancakes** (serves 4) and scale it to **8 servings** — the flour goes from `250 g` to `500 g`, milk from `300 ml` to `600 ml`, and eggs from `2 pcs` to `4 pcs`. Every ingredient is scaled by the same factor, so the recipe stays balanced.

---

## 🧠 How It Works

1. **Scaling factor** = `target servings ÷ original servings`
2. Each ingredient quantity is multiplied by the scaling factor.
3. Quantities are rounded sensibly (`pcs` to whole numbers, others to 1 decimal place).
4. Units are converted for readability (`g ↔ kg`, `ml ↔ l`).

---

## 🛠️ Built With

- **Python 3** — plain standard library only, zero external dependencies
- Runs in any terminal on Windows, macOS, and Linux

---

## 📁 Project Structure

```text
RecipeScaler/
├── recipe_scaler.py   # Main program (samples, scaling, conversion, shopping list)
└── README.md          # This file
```

---

## 🔮 Future Improvements

- [ ] More sample recipes
- [ ] Save and load your own recipes
- [ ] Imperial unit support (oz, lb, fl oz)
- [ ] A simple graphical interface

---

## 👨‍💻 Author

**FAZAL HAQ** — AI Development student, building practical Python projects.

- GitHub: [@fazalhaq2004](https://github.com/fazalhaq2004)

⭐ If you found this project useful, consider giving it a star!
