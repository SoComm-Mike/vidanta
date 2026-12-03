import re
# (pattern, level). Highest match wins. Applied to lowercase "name. desc".
RULES = [
    (r"\b(a la diabla|diabla|chile de [aá]rbol|chiltep[ií]n|very spicy|extra spicy)\b", 3),
    (r"habanero (mayo|mayonnaise|chili mayonnaise)", 2),
    (r"habanero", 3),
    (r"\b(serrano)\b(?! ham)", 2),
    (r"jalape[nñ]o", 2),
    (r"\baguachile\b", 2),
    (r"\b(sichuan|szechuan|kung pao|dandan|fra diavolo|arriera|red thai curry|dinamita)\b", 2),
    (r"\bspicy\b", 2),
    (r"\bbuffalo\b", 2),
    (r"\bspiced margarita|margarita spiced\b", 2),
    (r"\b(chipotle|morita|sriracha|tabasco|cajun|togarashi|shichimi|pi?qu[ií]n|chili powder|chili sauce|dried chili|chamoy|yellow curry|birria|hot sauce|tajín)\b", 1),
]
# Things that look spicy by keyword but are not (or are explicitly mild).
NOT = [r"ancho reyes", r"serrano ham", r"jalape[nñ]o poppers", r"tartar", r"spiced (maple|honey|rum|syrup)", r"spice syrup", r"spiced vinegar"]
# Hand corrections by item name (lowercase). None = no peppers.
OVERRIDE = {
    "jalapeño poppers": 1, "jalapeno poppers": 1,
    "tabasco roll": 2,
    "fire roll": 2,
    "spicy tuna": 2,
    "mango habanero wings": 3,
    "cielo rojo": 1, "michelada": 1, "chelada": None,
    "classic": None,
}
DRINK_MEALS = re.compile(r"drink|cocktail|mixology|spirits|happy hour|beer|bar|smooth|coco|cantarito|michelada|coffee|wine", re.I)

def heat(item, meal="", section=""):
    name = item.get("name", ""); n = name.lower()
    if n in OVERRIDE:
        return OVERRIDE[n] or 0
    text = (name + ". " + (item.get("desc") or "")).lower()
    text = re.sub(r"heads up:.*", "", text)
    for p in NOT:
        text = re.sub(p, " ", text)
    lvl = 0
    for pat, v in RULES:
        if re.search(pat, text):
            lvl = max(lvl, v)
    drinky = DRINK_MEALS.search(meal + " " + section)
    if drinky:
        # drinks: only flag clear chili heat, cap at 2
        if lvl and not re.search(r"jalape|habanero|spicy|serrano|chili|chile|piqu|tabasco", text):
            lvl = 0
        lvl = min(lvl, 2)
    return lvl
