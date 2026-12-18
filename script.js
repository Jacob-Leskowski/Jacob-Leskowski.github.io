var titles = ['about', 'projects', 'languages', 'education', 'accomplishments'];

function titleCase(s) {
    // geeksforgeeks.org
    return s.toLowerCase()
        .split(' ')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}
class Section {
    constructor(name) {
        this.name = name;
        this.addSection();
        this.update();
        this.partner = null;
    }

    addSection() {
        this.button = document.getElementById(this.name + "Button");
        this.section = document.getElementById(this.name + "Section");
        this.bar = document.getElementById(this.name + "Bar");
        this.case = document.getElementById(this.name + "Case");
        this.state = false;
        this.button.addEventListener('click', function (event) {
            console.log(this.name);
            sections[titles.indexOf(event.target.id.replace("Button", ""))].flip();
        });
    }

    addPartner(partner) {
        this.partner = partner;
        console.log(`${titleCase(this.name)} and ${titleCase(partner.name)} are engaged!`)
    }

    hide(isCo = false) {
        console.log(`Hiding ${this.name}`);
        this.section.style.display = 'none';
        // this.case.style.flexDirection = "row";
        this.button.style.display = "inline";
        this.button.style.display = "inline";
        if (window.innerWidth < 1400) {
            this.button.style.flex = "1 1 200px;";
        } else {
            this.button.style.flex = "none";

            // counterPart
            if (this.name != "about" && !isCo) {
                this.partner.forceHide(true); // TODO
            }
        }
    }

    show(isCo = false) {
        console.log(`Showing ${this.name}`);
        this.section.style.display = 'block';
        // this.case.style.flexDirection = "column";
        this.button.style.display = "block";
        this.bar.style.display = "block";
        if (window.innerWidth < 1400) {
            this.bar.style.flex = "auto";
        } else {
            this.bar.style.flex = "none";

            // counterPart
            if (this.name != "about" && !isCo) {
                this.partner.forceShow(true);
            }
        }
    }


    forceShow(isCo = false) {
        this.state = false;
        this.update(isCo);
    }


    forceHide(isCo = false) {
        this.state = true;
        this.update(isCo);
    }

    update(isCo = false) {
        if (this.state) {
            this.hide(isCo);
        } else {
            this.show(isCo);
        }
    }

    flip(isCo = false) {
        this.state = !this.state;
        this.update(isCo);
    }

}

if (false) {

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

    function updateAll() {
        for (var i = 0; i < titles.length; i++) {
            update(i);
        }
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
    }
    i = null;

} else {

    var sections = [];

    for (var i = 0; i < titles.length; i++) {
        sections.push(new Section(titles[i]));
    }
    i = null;

    for (var i = 0; i < titles.length; i++) {
        if (i == 0) {
            continue;
        }
        sections[i].addPartner(sections[i + (2 * (i % 2)) - 1]);
    }
    i = null;


    function updateAll() {
        for (var i = 0; i < sections.length; i++) {
            sections[i].update();
        }
    }

}


window.addEventListener('resize', function (event) {
    updateAll();
}, true);