import json

with open("cards.json", "r") as f:
    cards = json.load(f)

sections: list[str] = [section["title"] for section in cards]

allCards: list[dict[str, str | dict[str, str]]] = []
for section in cards:
    allCards.extend(section["cards"])

# region Javascript

with open("script.js", "r") as f:
    javascript: str = f.read()

javascript: str = javascript.replace(
    javascript.split("var titles = ")[1].split(";")[0], str(sections)
)

with open("script.js", "w") as f:
    f.write(javascript)

# endregion

# region CSS

with open("style.css", "r") as f:
    css: str = f.read()

svgindex: int = css.find(".infoCard:hover svg {")

# endregion
