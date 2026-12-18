# CSS hover effects can not be added by js.

from pathlib import Path
import pyperclip as ppc
from html import escape
import json
import re

from sympy import false

with open("cards.json", "r") as f:
    cards = json.load(f)

sectionTitles: list[str] = [section["title"] for section in cards]

allCards: list[dict[str, str | dict[str, str]]] = []
for section in cards:
    allCards.extend(section["cards"])

# region Javascript

with open("script.js", "r") as f:
    javascript: str = f.read()

subTitles: list[str] = [
    escape(section["title"][:1].lower() + section["title"][1:]) for section in cards
]
subTitles.insert(0, "about")

javascript: str = javascript.replace(
    javascript.split("var titles = ")[1].split(";")[0], str(subTitles)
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
    fill: DARK;
    background-color: LIGHT;
}

.infoCard:hover #REPLACEID {
    fill: LIGHT;
    background-color: DARK;
}
    """

    for card in section["cards"]:
        newHovers += (
            template.replace("REPLACEID", card["id"])
            .replace("LIGHT", card["color"]["Light"])
            .replace("DARK", card["color"]["Dark"])
        )

    newHovers += "/* #endregion */"

with open("style.css", "w") as f:
    f.write(css.replace(oldHovers, newHovers))

# region HTML

template = Path("index.html")
html = template.read_text(encoding="utf-8")
wrapper = '<main class="overallCardCase">'
start = html.index(wrapper)
footer = html.index('<a href="#aboutCase">', start)
end = html.rindex("</main>", start, footer) + len("</main>")

# Older cardMaker exports contain the markup before the SVG instead of its paths.
icons = {
    match[1]: match[0]
    for match in re.finditer(
        r'<svg\b[^>]*\bid="([^"]+)"[^>]*>.*?</svg>', html[start:end], re.S
    )
}


def card_logo(card):
    logo = card.get("logo", "").strip()
    svg_id = card["id"] + "SVG"
    if not logo.startswith("<svg") or "<aside" in logo or not logo.endswith("</svg>"):
        logo = icons.get(card.get("tempID", "") + "SVG") or icons.get(svg_id)
        if not logo:
            raise ValueError(f"Missing SVG for {card['name']}")
    return re.sub(r'<svg\b(?:\s+id="[^"]*")?', f'<svg id="{svg_id}"', logo, count=1)


lines = []
for i in range(0, len(cards), 2):
    lines.append(wrapper)
    for section in cards[i : i + 2]:
        title = section["title"]
        key = escape(title[:1].lower() + title[1:])
        lines.extend(
            [
                f'    <section id="{key}Case" class="largeCase">',
                f'        <h2 id="{key}Button" class="unselectable">{escape(title)}</h2>',
                f'        <section id="{key}Section">',
            ]
        )
        for card in section["cards"]:
            classes = "infoCard asdCard" if card.get("asd", False) else "infoCard"
            lines.extend(
                [
                    f'            <a href="{escape(card["link"])}" target="_blank">',
                    f'                <aside class="{classes}">',
                    f"                    {card_logo(card)}",
                    '                    <div class="infoCardContent">',
                    f"                        <h3>{escape(card['name'])}</h3>",
                    f"                        <p>{escape(card['description'])}</p>",
                    "                    </div>",
                    "                </aside>",
                    "            </a>",
                ]
            )
        lines.extend(
            [
                "        </section>",
                f'        <div id="{key}Bar" class="hiddenBar"></div>',
                '        <div class="doubleSpacing"></div>',
                "    </section>",
            ]
        )
    lines.append("</main>")

html = html[:start] + "\n        ".join(lines) + html[end:]
print(html)
ppc.copy(html)

# endregion
