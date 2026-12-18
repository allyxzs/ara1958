"""Gluten-free flour blend analysis: shares, scaling, hydration, binders."""
import json

HYDRATION = {  # starting ranges, % of flour-blend weight
    "bread": (78, 92),
    "cake": (55, 70),
    "cookies": (35, 45),
    "pasta": (45, 55),
}
KINDS = ("whole grain", "starch", "binder", "other")


def demo_input():
    return {
        "product": "bread",
        "target_grams": 500,
        "blend": [
            {"flour": "Brown rice flour", "grams": 200, "kind": "whole grain", "protein_pct": 7},
            {"flour": "Sorghum flour", "grams": 120, "kind": "whole grain", "protein_pct": 10},
            {"flour": "Tapioca starch", "grams": 110, "kind": "starch", "protein_pct": 0},
            {"flour": "Potato starch", "grams": 50, "kind": "starch", "protein_pct": 0},
            {"flour": "Psyllium husk", "grams": 20, "kind": "binder", "protein_pct": 0},
        ],
    }


def _round1(v):
    r = round(v * 10) / 10
    return int(r) if r == int(r) else r


def analyse(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    blend = data.get("blend")
    if not blend or not isinstance(blend, list):
        raise ValueError("blend must be a non-empty array")
    product = data.get("product", "bread")
    if product not in HYDRATION:
        raise ValueError(f"unknown product {product!r} (use bread, cake, cookies, pasta)")
    items = []
    for it in blend:
        name = it.get("flour")
        grams = it.get("grams")
        kind = it.get("kind", "other")
        if not name:
            raise ValueError("blend item missing flour")
        if not isinstance(grams, (int, float)) or grams <= 0:
            raise ValueError(f"{name} grams must be positive")
        if kind not in KINDS:
            raise ValueError(f"{name} kind must be one of {KINDS}")
        protein = it.get("protein_pct", 0)
        if not isinstance(protein, (int, float)) or protein < 0 or protein > 100:
            raise ValueError(f"{name} protein_pct must be between 0 and 100")
        items.append({"flour": name, "grams": grams, "kind": kind, "protein_pct": protein})
    total = sum(i["grams"] for i in items)
    target = data.get("target_grams", total)
    if not isinstance(target, (int, float)) or target <= 0:
        raise ValueError("target_grams must be positive")

    def share(kind):
        return _round1(sum(i["grams"] for i in items if i["kind"] == kind) / total * 100)

    starch, whole, binder = share("starch"), share("whole grain"), share("binder")
    protein_pct = _round1(sum(i["grams"] * i["protein_pct"] for i in items) / total)
    lo, hi = HYDRATION[product]
    scaled = [
        {"flour": i["flour"], "grams": _round1(i["grams"] / total * target),
         "pct": _round1(i["grams"] / total * 100)}
        for i in items
    ]
    notes = []
    if starch < 20:
        notes.append("starch share is low: crumb may be dense; consider 25-40% starch")
    elif starch > 50:
        notes.append("starch share is high: tender but fragile; add whole-grain flour or binder")
    else:
        notes.append("starch share in a workable range for structure and tenderness")
    psyllium = sum(i["grams"] for i in items if "psyllium" in i["flour"].lower()) / total * 100
    if product == "bread" and psyllium >= 3:
        notes.append(f"psyllium at {_round1(psyllium):g}% should bind a bread dough; gel it in the water first")
    elif binder == 0 and product in ("bread", "pasta"):
        notes.append("no binder listed: bread/pasta usually need psyllium (3-5%) or xanthan (0.5-1%)")
    notes.append("add water gradually: gluten-free doughs firm up as they rest")
    return {
        "product": product,
        "total_g": _round1(total),
        "starch_pct": starch,
        "whole_grain_pct": whole,
        "binder_pct": binder,
        "protein_pct": protein_pct,
        "hydration_pct": [lo, hi],
        "water_g": [_round1(target * lo / 100), _round1(target * hi / 100)],
        "scaled": scaled,
        "notes": notes,
    }


def run_json(src):
    try:
        data = json.loads(src)
    except json.JSONDecodeError as e:
        raise ValueError(f"invalid JSON: {e}") from e
    return json.dumps(analyse(data), ensure_ascii=False, indent=2)


def demo_json():
    return json.dumps(analyse(demo_input()), ensure_ascii=False, indent=2)


def demo_bars():
    r = analyse(demo_input())
    return [(s["flour"], s["pct"], "%") for s in r["scaled"]]
