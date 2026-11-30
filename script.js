// debug value
var working = 0;

var titles = ["about", "projects", "languages", "education", "accomplishments"];

class Card {
    constructor(name, description, link, asd, logo, dark, light) {
        this.name = name;
        this.description = description;
        this.link = link;
        this.asd = asd;
        this.logo = logo;
        this.dark = dark;
        this.light = light;
    }


}
class CardCases {
    constructor(name) {
        this.name = name
        this.button = document.getElementById(titles[this.name] + "Button");
        this.section = document.getElementById(titles[this.name] + "Section");
        this.bar = document.getElementById(titles[this.name] + "Bar");
        this.case = document.getElementById(titles[this.name] + "Case");
        this.state = false;
        this.friend = null;
    }

    addSensor() {
        sectionButtons[index].addEventListener('click', function (event) {
            index = titles.indexOf(event.target.id.replace("Button", ""));
            flip(index);
        });
    }
}

var sectionButtons = []
var sectionSections = []
var sectionBars = []
var sectionCase = []
var sectionStates = []

function hideSection(index, isCo = false) {
    console.log(`Hiding ${index}`);
    sectionSections[index].style.display = 'none';
    // sectionCase[index].style.flexDirection = "row";
    sectionButtons[index].style.display = "inline";
    sectionBars[index].style.display = "inline";
    if (window.innerWidth < 1400) {
        sectionBars[index].style.flex = "1 1 200px;";
    } else {
        sectionBars[index].style.flex = "none";

        // counterPart
        if (index != 0 && !isCo) {
            forceHide(index + (2 * (index % 2)) - 1, true);
        }
    }
}

function showSection(index, isCo = false) {
    console.log(`Showing ${index}`);
    sectionSections[index].style.display = 'block';
    // sectionCase[index].style.flexDirection = "column";
    sectionButtons[index].style.display = "block";
    sectionBars[index].style.display = "block";
    if (window.innerWidth < 1400) {
        sectionBars[index].style.flex = "auto";
    } else {
        sectionBars[index].style.flex = "none";
        // counterPart
        if (index != 0 && !isCo) {
            forceShow(index + (2 * (index % 2)) - 1, true);
        }
    }
}

function update(index, isCo = false) {
    if (sectionStates[index]) {
        hideSection(index, isCo);
    } else {
        showSection(index, isCo);
    }
}

function updateAll() {
    for (var i = 0; i < titles.length; i++) {
        update(i);
    }
}

function forceShow(index, isCo = false) {
    sectionStates[index] = false;
    update(index, isCo);
}


function forceHide(index, isCo = false) {
    sectionStates[index] = true;
    update(index, isCo);
}

function flip(index, isCo = false) {
    sectionStates[index] = !sectionStates[index];
    update(index, isCo);
}

function addSection(index) {
    sectionButtons.push(document.getElementById(titles[index] + "Button"));
    sectionSections.push(document.getElementById(titles[index] + "Section"));
    sectionBars.push(document.getElementById(titles[index] + "Bar"));
    sectionCase.push(document.getElementById(titles[index] + "Case"));
    sectionStates.push(false);
    sectionButtons[index].addEventListener('click', function (event) {
        index = titles.indexOf(event.target.id.replace("Button", ""));
        flip(index);
    });
}

for (var i = 0; i < titles.length; i++) {
    addSection(i);
    if (i < working) {
        flip(i);
    }
}
i = null;

window.addEventListener('resize', function (event) {
    updateAll();
}, true);