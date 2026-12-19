"""Iron-rich Indian diet planner. Educational only, not medical advice."""
from dataclasses import dataclass

FOODS = {  # name: (iron mg per serving, serving label, heme?)
    "ragi porridge": (3.9, "1 bowl", False), "bajra roti": (2.5, "2 rotis", False),
    "rajma curry": (3.5, "1 bowl", False), "chana masala": (4.7, "1 bowl", False),
    "palak paneer": (3.2, "1 bowl", False), "dates": (1.8, "6 dates", False),
    "jaggery": (2.6, "30 g", False), "sesame laddoo": (2.8, "2 pieces", False),
    "egg curry": (2.4, "2 eggs", True), "chicken curry": (1.6, "150 g", True),
    "fortified cereal": (4.5, "40 g", False), "soybean curry": (5.1, "1 bowl", False),
}
RDA = {"adult man": 19, "adult woman": 29, "teen girl": 32, "pregnant": 27, "child 7-9": 15}

@dataclass
class Meal:
    food: str
    servings: float = 1.0
    with_vitamin_c: bool = False
    tea_with_meal: bool = False
    calcium_with_meal: bool = False

def absorbed_iron(meals):
    total_intake = 0.0; absorbed = 0.0; detail = []
    for meal in meals:
        if meal.food not in FOODS: raise ValueError(f"unknown food: {meal.food}")
        iron, label, heme = FOODS[meal.food]; intake = iron * meal.servings
        rate = 0.25 if heme else 0.08
        if meal.with_vitamin_c and not heme: rate *= 2.0
        if meal.tea_with_meal: rate *= 0.5
        if meal.calcium_with_meal and not heme: rate *= 0.7
        total_intake += intake; absorbed += intake * rate
        detail.append((meal.food, label, intake, intake * rate))
    return total_intake, absorbed, detail

def score(meals, group="adult woman"):
    intake, absorbed, detail = absorbed_iron(meals)
    target = RDA[group]
    return {"intake_mg": intake, "absorbed_mg": absorbed, "target_mg": target,
            "percent_of_rda": intake / target * 100, "detail": detail}

def tips(result):
    out = ["Pair plant iron with lemon/amla/guava (vitamin C) to boost absorption."]
    if result["percent_of_rda"] < 80:
        out.append("Intake is below target: add rajma/chana/soybean or fortified foods.")
    out += ["Keep tea/coffee at least 1 hour away from iron-rich meals.",
            "Get ferritin/haemoglobin tested; diet alone may not fix diagnosed anaemia."]
    return out

def demo():
    meals = [Meal("ragi porridge", 1, with_vitamin_c=True),
             Meal("chana masala", 1, with_vitamin_c=True),
             Meal("dates", 1), Meal("sesame laddoo", 1),
             Meal("palak paneer", 1, tea_with_meal=True),
             Meal("bajra roti", 1)]
    result = score(meals, "teen girl")
    print("=== Iron Deficiency Diet Planner ===")
    for food, label, intake, absorbed in result["detail"]:
        print(f"{food} ({label}): {intake:.1f} mg iron, ~{absorbed:.2f} mg absorbed")
    print(f"Total {result['intake_mg']:.1f} mg vs RDA {result['target_mg']} mg "
          f"({result['percent_of_rda']:.0f}%), absorbed ~{result['absorbed_mg']:.2f} mg")
    for tip in tips(result): print("-", tip)

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Pair plant iron with vitamin C",
    "Keep tea away from iron meals",
    "Cook in iron kadhai where practical",
    "Test haemoglobin and ferritin",
    "Seek doctor advice if anaemic",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
