import json

with open("cards.json", "r") as f:
    cards = json.load(f)

sectionTitles: list[str] = [section["title"] for section in cards]

allCards: list[dict[str, str | dict[str, str]]] = []
for section in cards:
    allCards.extend(section["cards"])

# region Javascript

with open("script.js", "r") as f:
    javascript: str = f.read()

javascript: str = javascript.replace(
    javascript.split("var titles = ")[1].split(";")[0], str(sectionTitles)
)

with open("script.js", "w") as f:
    f.write(javascript)

# endregion

# region CSS

with open("style.css", "r") as f:
    css: str = f.read()

svgindex: int = css.find(".infoCard:hover svg {")
svgindex: int = css.find("#endregion", svgindex)
endsvg: int = css.find("/* #region Footer */", svgindex) - 2
oldHovers: str = css[svgindex:endsvg]

newHovers: str = ""
for section in cards:
    newHovers += f"/* #region {section['title']} SVG Hovers */"

    template: str = """
#REPLACEIDSVG {
    fill: var(DARK);
    background-color: var(LIGHT);
}

.infoCard:hover #REPLACEID {
    fill: var(LIGHT);
    background-color: var(DARK);
}
    """

    for card in section["cards"]:
        newHovers += (
            template.replace("#REPLACEID", card["id"])
            .replace("LIGHT", card["color"]["light"])
            .replace("DARK", card["color"]["dark"])
        )

    newHovers += "/* #endregion */"

with open("style.css", "w") as f:
    f.write(css.replace(oldHovers, "replace later"))

# endregion

with open("index.html", "r") as f:
    html: str = f.read()

startCardIndex: int = html.find('<main class="overallCardCase">') + len(
    '<main class="overallCardCase">'
)
endCardIndex: int = html.find('<a href="#aboutCase">', startCardIndex) - 1
oldCards: str = html[startCardIndex:endCardIndex]

newCards: str = ""
overall: bool = True
for section in cards:
    # overall startng
    if overall:
        newCards += '<main class="overallCardCase">'

    # section starting
    newCards += f'<section id="{section["title"]}Case" class="largeCase"><h2 id="{section["title"]}Button" class="unselectable">{section["title"]}</h2><section id="{section["title"]}Section">'

    # Cards
    for card in section["cards"]:
        newCards += f'<a href="{card["link"]}" target="_blank"><aside class="infoCard {"asdCard" if card["asd"] else ""}">{card["logo"]}<div class="infoCardContent"><h3>{card["name"]}</h3><p>{card["description"]}</p></div></aside></a>'

    # section ending
    newCards += f'</section><div id="{section["title"]}Bar" class="hiddenBar"></div><div class="doubleSpacing"></div></section>'

    # overall ending
    if not overall:
        newCards += "</main>"
    overall = not overall

html = html.replace(oldCards, newCards)

with open("index.html", "w") as f:
    f.write(html)
