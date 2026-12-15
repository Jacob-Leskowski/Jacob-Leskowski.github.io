import json


def printDic(dic: dict) -> None:
    print(json.dumps(dic, sort_keys=True, indent=4, separators=(",", ": ")))


html = """
<section id="projectsCase" class="largeCase">
    <h2 id="projectsButton" class="unselectable">Projects</h2>
    <section id="projectsSection">
        <!--"https://macro-maker.com"-->
        <a href="https://google.com" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/macro-maker_icon.png" alt="Macro-Maker"> -->
                <svg id="macroMakerSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M16.2,21.9q-1.6-0.25-2.74-1.4t-1.39-2.75h1.47q0.22,1 0.94,1.71q0.71,0.71 1.71,0.94v1.5Zm1.5,0.03V20.4q1.2-0.27 1.98-1.2T20.45,17t-0.78-2.2q-0.77-0.92-1.98-1.2V12.08q1.8,0.28 3.03,1.66q1.23,1.39 1.23,3.26t-1.23,3.26T17.7,21.93Zm-5.62-5.68q0.25-1.6 1.39-2.75t2.74-1.4v1.5q-1,0.22-1.71,0.94t-0.94,1.71H12.08ZM15.95,19V15l3.1,2l-3.1,2ZM12,12ZM9.25,22l-0.4-3.2q-0.32-0.13-0.61-0.3T7.68,18.13L4.7,19.38L1.95,14.63l2.58-1.95Q4.5,12.5 4.5,12.34q0-0.16 0-0.34t0-0.34t0.03-0.34L1.95,9.38L4.7,4.63L7.68,5.88Q7.95,5.68 8.25,5.5t0.6-0.3L9.25,2h5.5l0.4,3.2q0.33,0.13 0.61,0.3t0.56,0.38L19.3,4.63l2.75,4.75l-1.85,1.4q-0.55-0.27-1.13-0.46t-1.22-0.26l1.57-1.2l-0.98-1.7L15.98,8.2q-0.55-0.57-1.21-0.96T13.33,6.65L13,4H11.03L10.68,6.65Q9.9,6.85 9.24,7.24T8.03,8.17L5.55,7.15L4.58,8.85l2.15,1.6Q6.6,10.83 6.55,11.2T6.5,12q0,0.4 0.05,0.77t0.17,0.75L4.58,15.15l0.98,1.7L8.03,15.8q0.43,0.43 0.91,0.76Q9.43,16.9 10,17.13q0.03,1.43 0.59,2.68T12.1,22H9.25Zm1.03-6.98q0.15-0.5 0.36-0.96t0.49-0.89q-0.27-0.2-0.42-0.51T10.55,12q0-0.63 0.44-1.06t1.06-0.44q0.35,0 0.68,0.16t0.52,0.44q0.43-0.28 0.88-0.49t0.95-0.34q-0.45-0.8-1.25-1.29T12.05,8.5q-1.47,0-2.49,1.02T8.55,12q0,0.95 0.46,1.76t1.26,1.26Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Macro-Maker</h3>
                    <p>A tool for creating and managing macros in various applications.</p>
                </div>
            </aside>
        </a>
        <a href="https://jacob-leskowski.github.io/gogamesjack/" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/gogamesjack.jpg" alt="Go Games Jack"> -->
                <svg id="gogamesjackSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"
                    height="24px" width="24px" fill="#321D71">
                    <path
                        d="M4.73,20q-1.5,0-2.56-1.07t-1.11-2.6q0-0.22 0.02-0.45t0.08-0.45l2.1-8.4Q3.6,5.68 4.68,4.84T7.13,4h9.75q1.38,0 2.45,0.84q1.07,0.84 1.42,2.19l2.1,8.4q0.05,0.23 0.09,0.46t0.04,0.46q0,1.52-1.09,2.59T19.28,20q-1.05,0-1.95-0.55q-0.9-0.55-1.35-1.5l-0.7-1.45q-0.13-0.25-0.38-0.38T14.38,16H9.63Q9.35,16 9.1,16.13T8.73,16.5l-0.7,1.45q-0.45,0.95-1.35,1.5T4.73,20ZM4.8,18q0.47,0 0.86-0.25t0.59-0.68l0.7-1.42q0.38-0.78 1.1-1.21T9.63,14h4.75q0.85,0 1.58,0.45t1.12,1.2l0.7,1.42q0.2,0.43 0.59,0.68T19.23,18q0.7,0 1.2-0.46t0.53-1.16q0,0.02-0.05-0.47L18.8,7.52q-0.18-0.68-0.7-1.1T16.88,6H7.13Q6.43,6 5.89,6.43T5.2,7.52L3.1,15.9q-0.05,0.15-0.05,0.45q0,0.7 0.51,1.17Q4.08,18 4.8,18Zm9.41-7.29Q14.5,10.43 14.5,10q0-0.43-0.29-0.71T13.5,9T12.79,9.29T12.5,10t0.29,0.71T13.5,11t0.71-0.29Zm2-2Q16.5,8.42 16.5,8q0-0.43-0.29-0.71T15.5,7T14.79,7.29T14.5,8q0,0.42 0.29,0.71T15.5,9t0.71-0.29Zm0,4Q16.5,12.43 16.5,12t-0.29-0.71T15.5,11t-0.71,0.29T14.5,12t0.29,0.71T15.5,13t0.71-0.29Zm2-2Q18.5,10.43 18.5,10q0-0.43-0.29-0.71T17.5,9T16.79,9.29T16.5,10t0.29,0.71T17.5,11t0.71-0.29ZM9.04,12.29q0.21-0.21 0.21-0.54v-1h1q0.33,0 0.54-0.21T11,10q0-0.33-0.21-0.54T10.25,9.25h-1v-1q0-0.32-0.21-0.54Q8.83,7.5 8.5,7.5q-0.32,0-0.54,0.21Q7.75,7.93 7.75,8.25v1h-1q-0.32,0-0.54,0.21T6,10t0.21,0.54t0.54,0.21h1v1q0,0.32 0.21,0.54T8.5,12.5q0.33,0 0.54-0.21ZM12,12Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Go Games Jack</h3>
                    <p>A tool for creating and managing macros in various applications.</p>
                </div>
            </aside>
        </a>
        <a href="https://jacob-leskowski.github.io/Procrastinator/" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/gogamesjack.jpg" alt="Go Games Jack"> -->
                <svg id="procrastinatorSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"
                    height="24px" width="24px" fill="#321D71">
                    <path
                        d="M5,22q-0.83,0-1.41-0.59T3,20V6Q3,5.18 3.59,4.59T5,4H6V2H8V4h8V2h2V4h1q0.83,0 1.41,0.59Q21,5.18 21,6V20q0,0.82-0.59,1.41T19,22H5Zm0-2H19V10H5V20ZM5,8H19V6H5V8ZM5,8V6V8Zm7,6q-0.42,0-0.71-0.29Q11,13.43 11,13t0.29-0.71T12,12t0.71,0.29T13,13t-0.29,0.71T12,14ZM7.29,13.71Q7,13.43 7,13t0.29-0.71T8,12t0.71,0.29T9,13T8.71,13.71T8,14q-0.42,0-0.71-0.29ZM16,14q-0.42,0-0.71-0.29Q15,13.43 15,13t0.29-0.71T16,12q0.43,0 0.71,0.29T17,13t-0.29,0.71T16,14Zm-4,4q-0.42,0-0.71-0.29Q11,17.43 11,17t0.29-0.71T12,16t0.71,0.29T13,17t-0.29,0.71T12,18ZM7.29,17.71Q7,17.43 7,17t0.29-0.71T8,16t0.71,0.29T9,17T8.71,17.71T8,18q-0.42,0-0.71-0.29ZM16,18q-0.42,0-0.71-0.29Q15,17.43 15,17t0.29-0.71T16,16q0.43,0 0.71,0.29T17,17t-0.29,0.71T16,18Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Procrastinator</h3>
                    <p>A tool for creating and managing macros in various applications.</p>
                </div>
            </aside>
        </a>
    </section>
</section>

<section id="languagesCase" class="largeCase">
    <h2 id="languagesButton" class="unselectable">Languages</h2>
    <section id="languagesSection">
        <a href="https://www.python.org" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/pythonLogo.webp" alt="Python"> -->
                <svg id="pythonSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                    <path d="M19.14,7.5A2.86,2.86 0 0,1 22,10.36V14.14A2.86,2.86 0 0,1 19.14,17H12C12,17.39
                    12.32,17.96 12.71,17.96H17V19.64A2.86,2.86 0 0,1 14.14,22.5H9.86A2.86,2.86 0 0,1
                    7,19.64V15.89C7,14.31 8.28,13.04 9.86,13.04H15.11C16.69,13.04 17.96,11.76
                    17.96,10.18V7.5H19.14M14.86,19.29C14.46,19.29 14.14,19.59 14.14,20.18C14.14,20.77
                    14.46,20.89 14.86,20.89A0.71,0.71 0 0,0 15.57,20.18C15.57,19.59 15.25,19.29
                    14.86,19.29M4.86,17.5C3.28,17.5 2,16.22 2,14.64V10.86C2,9.28 3.28,8 4.86,8H12C12,7.61
                    11.68,7.04 11.29,7.04H7V5.36C7,3.78 8.28,2.5 9.86,2.5H14.14C15.72,2.5 17,3.78
                    17,5.36V9.11C17,10.69 15.72,11.96 14.14,11.96H8.89C7.31,11.96 6.04,13.24
                    6.04,14.82V17.5H4.86M9.14,5.71C9.54,5.71 9.86,5.41 9.86,4.82C9.86,4.23 9.54,4.11
                    9.14,4.11C8.75,4.11 8.43,4.23 8.43,4.82C8.43,5.41 8.75,5.71 9.14,5.71Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Python</h3>
                    <p>4+ Years</p>
                </div>
            </aside>
        </a>
        <a href="https://www.java.com" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/javaLogo.webp" alt="Java"> -->
                <svg id="javaSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                    <path d="M16.5,6.08C16.5,6.08 9.66,7.79 12.94,11.56C13.91,12.67 12.69,13.67
                    12.69,13.67C12.69,13.67 15.14,12.42 14,10.82C12.94,9.35 12.14,8.62
                    16.5,6.08M12.03,7.28C16.08,4.08 14,2 14,2C14.84,5.3 11.04,6.3 9.67,8.36C8.73,9.76
                    10.13,11.27 12,13C11.29,11.3 8.78,9.84 12.03,7.28M9.37,17.47C6.29,18.33 11.25,20.1
                    15.16,18.43C14.78,18.28 14.41,18.1 14.06,17.89C12.7,18.2 11.3,18.26
                    9.92,18.07C8.61,17.91 9.37,17.47 9.37,17.47M14.69,15.79C12.94,16.17 11.13,16.26
                    9.35,16.05C8.04,15.92 8.9,15.28 8.9,15.28C5.5,16.41 10.78,17.68 15.5,16.3C15.21,16.19
                    14.93,16 14.69,15.79M18.11,19.09C18.11,19.09 18.68,19.56 17.5,19.92C15.22,20.6
                    8.07,20.81 6.09,19.95C5.38,19.64 6.72,19.21 7.14,19.12C7.37,19.06 7.6,19.04
                    7.83,19.04C7.04,18.5 2.7,20.14 5.64,20.6C13.61,21.9 20.18,20
                    18.11,19.09M15.37,14.23C15.66,14.04 15.97,13.88 16.29,13.74C16.29,13.74 14.78,14
                    13.27,14.14C11.67,14.3 10.06,14.32 8.46,14.2C6.11,13.89 9.75,13 9.75,13C8.65,13
                    7.57,13.26 6.59,13.75C4.54,14.75 11.69,15.2 15.37,14.23M16.27,16.65C16.25,16.69
                    16.23,16.72 16.19,16.75C21.2,15.44 19.36,12.11 16.96,12.94C16.83,13 16.72,13.08
                    16.65,13.19C16.79,13.14 16.93,13.1 17.08,13.07C18.28,12.83 20,14.7
                    16.27,16.65M16.4,21.26C13.39,21.78 10.31,21.82 7.28,21.4C7.28,21.4 7.74,21.78
                    10.09,21.93C13.69,22.16 19.22,21.8 19.35,20.1C19.38,20.11 19.12,20.75 16.4,21.26Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Java</h3>
                    <p>3+ Years</p>
                </div>
            </aside>
        </a>
        <a href="https://google.com" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/macro-maker_icon.png" alt="Macro-Maker"> -->
                <svg id="macroMakerSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M16.2,21.9q-1.6-0.25-2.74-1.4t-1.39-2.75h1.47q0.22,1 0.94,1.71q0.71,0.71 1.71,0.94v1.5Zm1.5,0.03V20.4q1.2-0.27 1.98-1.2T20.45,17t-0.78-2.2q-0.77-0.92-1.98-1.2V12.08q1.8,0.28 3.03,1.66q1.23,1.39 1.23,3.26t-1.23,3.26T17.7,21.93Zm-5.62-5.68q0.25-1.6 1.39-2.75t2.74-1.4v1.5q-1,0.22-1.71,0.94t-0.94,1.71H12.08ZM15.95,19V15l3.1,2l-3.1,2ZM12,12ZM9.25,22l-0.4-3.2q-0.32-0.13-0.61-0.3T7.68,18.13L4.7,19.38L1.95,14.63l2.58-1.95Q4.5,12.5 4.5,12.34q0-0.16 0-0.34t0-0.34t0.03-0.34L1.95,9.38L4.7,4.63L7.68,5.88Q7.95,5.68 8.25,5.5t0.6-0.3L9.25,2h5.5l0.4,3.2q0.33,0.13 0.61,0.3t0.56,0.38L19.3,4.63l2.75,4.75l-1.85,1.4q-0.55-0.27-1.13-0.46t-1.22-0.26l1.57-1.2l-0.98-1.7L15.98,8.2q-0.55-0.57-1.21-0.96T13.33,6.65L13,4H11.03L10.68,6.65Q9.9,6.85 9.24,7.24T8.03,8.17L5.55,7.15L4.58,8.85l2.15,1.6Q6.6,10.83 6.55,11.2T6.5,12q0,0.4 0.05,0.77t0.17,0.75L4.58,15.15l0.98,1.7L8.03,15.8q0.43,0.43 0.91,0.76Q9.43,16.9 10,17.13q0.03,1.43 0.59,2.68T12.1,22H9.25Zm1.03-6.98q0.15-0.5 0.36-0.96t0.49-0.89q-0.27-0.2-0.42-0.51T10.55,12q0-0.63 0.44-1.06t1.06-0.44q0.35,0 0.68,0.16t0.52,0.44q0.43-0.28 0.88-0.49t0.95-0.34q-0.45-0.8-1.25-1.29T12.05,8.5q-1.47,0-2.49,1.02T8.55,12q0,0.95 0.46,1.76t1.26,1.26Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Macro-Maker</h3>
                    <p>Since Release</p>
                </div>
            </aside>
        </a>
    </section>
</section>

<section id="educationCase" class="largeCase">
    <h2 id="educationButton" class="unselectable">Education</h2>
    <section id="educationSection">
        <a href="https://loynorrix.kalamazoopublicschools.com" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/loyNorixLogo.png" alt="Loy Norrix High School"> -->
                <svg id="norrixSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M12,21L5,17.2v-6L1,9L12,3L23,9v8H21V10.1l-2,1.1v6L12,21Zm0-8.3L18.85,9L12,5.3L5.15,9L12,12.7Zm0,6.03l5-2.7V12.25L12,15L7,12.25v3.77l5,2.7Zm0-6.03Zm0,2.25Zm0,0Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Loy Norrix High School (Senior)</h3>
                    <p>Graduation: 2027 | GPA: 4.03</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-computer-science-a" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/APCSA.png" alt="APCSA"> -->
                <svg id="csaSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M9,15V9h6v6H9Zm2-2h2V11H11v2ZM9,21V19H7q-0.82,0-1.41-0.59T5,17V15H3V13H5V11H3V9H5V7Q5,6.18 5.59,5.59T7,5H9V3h2V5h2V3h2V5h2q0.82,0 1.41,0.59Q19,6.18 19,7V9h2v2H19v2h2v2H19v2q0,0.82-0.59,1.41T17,19H15v2H13V19H11v2H9Zm8-4V7H7V17H17Zm-5-5Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - Computer Science A</h3>
                    <p>Exam Score: 4</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-computer-science-principles" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/APCSP.png" alt="APCSP"> -->
                <svg id="cspSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M3,22V15H6V11h5V9H8V2h8V9H13v2h5v4h3v7H13V15h3V13H8v2h3v7H3ZM10,7h4V4H10V7ZM5,20H9V17H5v3Zm10,0h4V17H15v3ZM12,7ZM9,17Zm6,0Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - Computer Science Principles</h3>
                    <p>Current Grade: A-</p>
                </div>
            </aside>
        </a>
        <a href="https://www.kresa.org/career-connect/programs-courses/cte?tag_id=155" target="_blank">
            <aside class="infoCard asdCard">
                <!-- <img src="./assets/img/cte.png" alt="CTE"> -->
                <svg id="cteSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M4,21q-0.82,0-1.41-0.59T2,19V8Q2,7.18 2.59,6.59T4,6H8V4Q8,3.17 8.59,2.59T10,2h4q0.83,0 1.41,0.59T16,4V6h4q0.83,0 1.41,0.59Q22,7.18 22,8V19q0,0.82-0.59,1.41T20,21H4ZM10,6h4V4H10V6Zm10,9H15v2H9V15H4v4H20V15Zm-9,0h2V13H11v2ZM4,13H9V11h6v2h5V8H4v5Zm8,1Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>KRESA's Career Technical Education - Computer Programming</h3>
                    <p>Current Grade: They Grade Stuff Weirdly, IDK</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-physics-1" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APPHY.png" alt="APPHY"> -->
                <svg id="phySVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M12.03,2q2.03,0 3.16,1.52T17.13,7q0.65,1.57 1.25,3.5q0.6,1.92 1.28,3.88q0.65,1.88 1.43,3.52t1.8,2.83q0.2,0.22 0.18,0.52t-0.22,0.52t-0.48,0.25T21.8,21.85q-1.97-1.55-3.25-3.46q-1.27-1.91-2.57-3.34q-0.85-0.95-1.81-1.5T12.03,13T9.89,13.55t-1.81,1.5q-1.3,1.43-2.58,3.34Q4.23,20.3 2.25,21.85q-0.27,0.2-0.55,0.17T1.23,21.78T1,21.25q-0.02-0.3 0.18-0.52q1.03-1.18 1.8-2.83T4.4,14.38q0.67-1.95 1.28-3.88Q6.28,8.57 6.93,7q0.8-1.95 1.94-3.48T12.03,2ZM10.25,4.97Q9.6,5.95 9.1,7Q8.45,8.4 7.94,10.01Q7.43,11.63 6.8,13.5q0.5-0.53 0.96-0.93t0.96-0.72q0.8-0.47 1.59-0.66T12.03,11t1.71,0.19t1.59,0.66q0.5,0.32 0.96,0.72t0.96,0.93q-0.63-1.88-1.14-3.49T14.95,7q-0.5-1.05-1.15-2.03T12.03,4T10.25,4.97ZM12.03,11Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - Physics 1</h3>
                    <p>Exam Score: 4</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-calculus-ab" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APCALC.png" alt="APCALC"> -->
                <svg id="calcSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path d="M6,20V18l6.5-6L6,6V4H18V7H10.78l5.38,5l-5.38,5H18v3H6Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - Calculus AB</h3>
                    <p>Current Grade: A+</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-precalculus" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APPC.png" alt="APPC"> -->
                <svg id="pcSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M10,18V16h1.55l2.63-3l-2.63-3H9.9L8.3,18.6q-0.2,1.13-0.93,1.76T5.53,21T3.7,20.4T3,18.8Q3,18 3.43,17.51T4.5,17.02q0.63,0 1.06,0.43T6,18.48Q6,18.6 5.99,18.7T5.95,18.93q0.13-0.03 0.21-0.14T6.3,18.48L7.85,10H5V8H8.23L8.75,5.15Q8.93,4.2 9.69,3.6T11.5,3q1.1,0 1.8,0.65T14,5.27q0,0.75-0.42,1.24T12.5,7q-0.63,0-1.06-0.43T11,5.52Q11,5.4 11.01,5.3t0.04-0.23Q10.9,5.13 10.83,5.22T10.7,5.52L10.28,8H15v2H14.2l1.3,1.47L16.8,10H16V8h5v2H19.45l-2.63,3l2.63,3H21v2H16V16h0.8l-1.3-1.5L14.2,16H15v2H10Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - Precalculus</h3>
                    <p>Exam Score: 5</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-united-states-government-and-politics"
            target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APGOV.png" alt="APGOV"> -->
                <svg id="govSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M5,17V10H7v7H5Zm6,0V10h2v7H11ZM2,21V19H22v2H2Zm15-4V10h2v7H17ZM2,8V6L12,1L22,6V8H2ZM6.45,6H12h5.55H6.45Zm0,0h11.1L12,3.25L6.45,6Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - United States Government and Politics </h3>
                    <p>Exam Score: 3</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-united-states-history" target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APUSH.png" alt="APUSH"> -->
                <svg id="ushSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M8,20q-0.82,0-1.41-0.59T6,18V15H9V12.75Q8.13,12.7 7.34,12.36T5.9,11.35v-1.1H4.75L1.5,7Q2.4,5.85 3.73,5.38T6.4,4.9Q7.08,4.9 7.71,5T9,5.38V4H21V17q0,1.25-0.88,2.13T18,20H8Zm3-5h6v2q0,0.43 0.29,0.71T18,18t0.71-0.29Q19,17.43 19,17V6H11V6.6l6,6V14H15.6l-2.85-2.85l-0.2,0.2q-0.35,0.35-0.74,0.63T11,12.4V15ZM5.6,8.25H7.9V10.4q0.3,0.2 0.63,0.28T9.2,10.75q0.57,0 1.04-0.18t0.91-0.63l0.2-0.2l-1.4-1.4Q9.23,7.63 8.33,7.26T6.4,6.9q-0.5,0-0.95,0.07T4.55,7.2L5.6,8.25ZM15,17H8v1h7.15q-0.07-0.23-0.11-0.48T15,17ZM8,18q0-0.23 0-0.48T8,17q0,0.25 0,0.5T8,18Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - United States History</h3>
                    <p>Exam Score: 3</p>
                </div>
            </aside>
        </a>
        <a href="https://apcentral.collegeboard.org/courses/ap-english-language-and-composition"
            target="_blank">
            <aside class="infoCard">
                <!-- <img src="./assets/img/APLANG.png" alt="APLANG"> -->
                <svg id="langSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M11,17.05V7.2Q9.98,6.6 8.83,6.3T6.5,6Q5.6,6 4.71,6.18T3,6.7v9.9q0.88-0.3 1.74-0.45T6.5,16q1.18,0 2.29,0.26T11,17.05ZM12,20q-1.2-0.95-2.6-1.48T6.5,18q-1.05,0-2.06,0.27T2.5,19.05q-0.52,0.27-1.01-0.03Q1,18.73 1,18.15V6.1Q1,5.82 1.14,5.57Q1.28,5.32 1.55,5.2Q2.7,4.6 3.95,4.3T6.5,4Q8.35,4 9.65,4.42t2.8,1.3q0.28,0.15 0.41,0.35T13,6.6V17.05q1.1-0.53 2.21-0.79T17.5,16q0.9,0 1.76,0.15T21,16.6V4.57q0.38,0.13 0.74,0.27T22.45,5.2q0.27,0.13 0.41,0.38T23,6.1V18.15q0,0.58-0.49,0.88q-0.49,0.3-1.01,0.03q-0.92-0.5-1.94-0.78T17.5,18q-1.5,0-2.9,0.52T12,20Zm3.5-6V3l3-1V13l-3,1ZM7,11.52Z" />
                </svg>

                <div class="infoCardContent">
                    <h3>Advanced Placement - English Language and Composition </h3>
                    <p>Current Grade: A-</p>
                </div>
            </aside>
        </a>
    </section>
</section>

<section id="accomplishmentsCase" class="largeCase">
    <h2 id="accomplishmentsButton" class="unselectable">Accomplishments</h2>
    <section id="accomplishmentsSection">
        <a href="https://www.themifa.org" target="_blank">
            <aside class="infoCard asdCard">
                <svg id="stateSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#48752C">
                    <path
                        d="M7,21V19h4V15.9q-1.22-0.28-2.19-1.04T7.4,12.95q-1.88-0.22-3.14-1.64T3,8V7Q3,6.18 3.59,5.59T5,5H7V3H17V5h2q0.83,0 1.41,0.59Q21,6.18 21,7V8q0,1.9-1.26,3.31T16.6,12.95q-0.45,1.15-1.41,1.91Q14.23,15.63 13,15.9V19h4v2H7ZM7,10.8V7H5V8Q5,8.95 5.55,9.71Q6.1,10.48 7,10.8Zm7.13,2.33Q15,12.25 15,11V5H9v6q0,1.25 0.88,2.13T12,14t2.13-0.88ZM17,10.8q0.9-0.32 1.45-1.09T19,8V7H17v3.8ZM12,9.5Z" />
                </svg>
                <div class="infoCardContent">
                    <h3>State Champion - Duo Commentary</h3>
                    <p>2025 MIFA State - Saginaw Valley State University </p>
                </div>
            </aside>
        </a>
        <a href="https://docs.google.com/spreadsheets/d/18g1NkPQkQB6PqhEOPWeGO4gqeU-8_AI-hYuqgG11hs0/edit?gid=1460677817#gid=1460677817"
            target="_blank">
            <aside class="infoCard">
                <svg id="interpSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#8C1A10">
                    <path
                        d="M19,7.5q0.43,0 0.71-0.29Q20,6.93 20,6.5T19.71,5.79T19,5.5T18.29,5.79T18,6.5t0.29,0.71T19,7.5Zm-4,0q0.43,0 0.71-0.29Q16,6.93 16,6.5T15.71,5.79T15,5.5T14.29,5.79T14,6.5t0.29,0.71T15,7.5Zm-0.5,3.4h5q0-0.88-0.76-1.39T17,9q-0.97,0-1.74,0.51T14.5,10.9ZM2.75,20.25Q1,18.5 1,16V9H13v7q0,2.5-1.75,4.25T7,22T2.75,20.25Zm7.08-1.43Q11,17.65 11,16V11H3v5q0,1.65 1.17,2.82T7,20t2.83-1.18ZM17,15q-0.65,0-1.29-0.14q-0.64-0.14-1.21-0.41V12.1q0.55,0.42 1.19,0.66T17,13q1.65,0 2.83-1.18T21,9V4H13V7.5H11V2H23V9q0,2.5-1.75,4.25T17,15ZM5,14.5q0.43,0 0.71-0.29Q6,13.93 6,13.5T5.71,12.79T5,12.5q-0.42,0-0.71,0.29T4,13.5t0.29,0.71T5,14.5Zm4.71-0.29Q10,13.93 10,13.5T9.71,12.79T9,12.5q-0.42,0-0.71,0.29T8,13.5t0.29,0.71Q8.58,14.5 9,14.5q0.43,0 0.71-0.29ZM8.74,17.39Q9.5,16.88 9.5,16h-5q0,0.88 0.76,1.39T7,17.9t1.74-0.51ZM7,15.5Zm10-7Z" />
                </svg>
                <div class="infoCardContent">
                    <h3>3rd - Duo Interpretation 9/10</h3>
                    <p>2024 MIFA State - Kellogg Community College </p>
                </div>
            </aside>
        </a>
        <a href="https://docs.google.com/presentation/d/12oZPLfXVlF02C2oO8wafXqfZOU_5VnlAeBoWwfpQm04/edit?slide=id.g3e64bf92faf_3_11#slide=id.g3e64bf92faf_3_11"
            target="_blank">
            <aside class="infoCard">
                <svg id="comSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#255290">
                    <path
                        d="M7,21V17.93Q4.4,17.58 2.7,15.6T1,11H3q0,2.07 1.46,3.54T8,16q0.13,0 0.25,0T8.5,15.98q0.33,0.5 0.7,0.94T10,17.73Q9.75,17.8 9.51,17.84Q9.28,17.88 9,17.93V21H7Zm0.5-7.05q-1.07-0.2-1.79-1.01T5,11V5Q5,3.75 5.88,2.88T8,2t2.13,0.88T11,5V9H7v2q0,0.77 0.13,1.51T7.5,13.95Zm6.38-0.82Q13,12.25 13,11V5q0-1.25 0.88-2.13T16,2t2.13,0.88T19,5v6q0,1.25-0.88,2.13T16,14t-2.13-0.88ZM15,21V17.93q-2.6-0.35-4.3-2.33T9,11h2q0,2.07 1.46,3.54T16,16t3.54-1.46T21,11h2q0,2.63-1.7,4.6T17,17.93V21H15Zm1.71-9.29Q17,11.43 17,11V5q0-0.43-0.29-0.71T16,4T15.29,4.29T15,5v6q0,0.42 0.29,0.71T16,12q0.43,0 0.71-0.29ZM16,8Z" />
                </svg>
                <div class="infoCardContent">
                    <h3>4th - Duo Commentary</h3>
                    <p>2026 MIFA State - Eastern Michigan University </p>
                </div>
            </aside>
        </a>
        <a href="https://kazoocivic.com\" target="_blank">
            <aside class="infoCard">
                <svg id="preformSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#321D71">
                    <path
                        d="M7.8,18q-1.28,0-2.44-0.45T3.28,16.23q-1.2-1.13-1.74-2.66Q1,12.02 1,10.38Q1,8.42 1.95,7.21T4.73,6Q5.08,6 5.39,6.06T6.03,6.25L12,8.48l5.98-2.22q0.32-0.13 0.64-0.19T19.28,6q1.82,0 2.77,1.21T23,10.38q0,1.65-0.54,3.19t-1.74,2.66q-0.93,0.88-2.09,1.32Q17.48,18 16.2,18q-1.65,0-2.8-0.75T12.25,16.5h-0.5q0,0-1.15,0.75T7.8,18Zm0-2q0.92,0 1.72-0.44T11,14.5h2q0.68,0.63 1.48,1.06T16.2,16q0.9,0 1.74-0.31q0.84-0.31 1.49-0.96q0.85-0.85 1.21-2T21,10.38q0-1.03-0.42-1.71Q20.15,7.97 19.23,8q-0.07,0-0.55,0.1L12,10.6L5.33,8.1Q5.2,8.05 5.06,8.02T4.78,8Q3.85,8 3.43,8.67T3,10.38q0,1.22 0.36,2.38t1.24,2q0.65,0.63 1.47,0.94T7.8,16Zm1.22-1.5q0.93,0 1.45-0.41Q11,13.68 11,12.95q0-1.22-1.61-2.34T5.98,9.5q-0.92,0-1.45,0.41T4,11.05q0,1.22 1.61,2.34T9.03,14.5ZM8.88,13q-0.95,0-2.06-0.63T5.5,11.1q0.13-0.05 0.29-0.09t0.34-0.04q0.95,0 2.06,0.64T9.5,12.9q-0.13,0.05-0.29,0.08T8.88,13Zm6.1,1.53q1.8,0 3.41-1.13T20,11.05q0-0.72-0.51-1.15q-0.51-0.42-1.46-0.42q-1.8,0-3.41,1.13T13,12.95q0,0.72 0.53,1.15t1.45,0.43ZM15.13,13q-0.17,0-0.32-0.03T14.53,12.9q0.2-0.65 1.31-1.27T17.9,11q0.17,0 0.32,0.02T18.5,11.1q-0.2,0.65-1.31,1.28T15.13,13ZM12,12Z" />
                </svg>
                <div class="infoCardContent">
                    <h3>25+ Productions</h3>
                    <p>Preformed in over 25 productions across the city.</p>
                </div>
            </aside>
        </a>
        <a href="https://www.themifa.org/debate.html" target="_blank">
            <aside class="infoCard">
                <svg id="debateSVG" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" height="24px"
                    width="24px" fill="#A96424">
                    <path
                        d="M22,22l-4-4H8q-0.82,0-1.41-0.59T6,16V15H17q0.82,0 1.41-0.59T19,13V6h1q0.83,0 1.41,0.59Q22,7.18 22,8V22ZM4,12.18L5.18,11H15V4H4v8.17ZM2,17V4Q2,3.17 2.59,2.59T4,2H15q0.83,0 1.41,0.59T17,4v7q0,0.82-0.59,1.41T15,13H6L2,17Zm2-6V4v7Z" />
                </svg>
                <div class="infoCardContent">
                    <h3>Founded Debate Norrix's Team</h3>
                    <p>Founder & Team Captain of Loy Norrix's First Debate Team </p>
                </div>
            </aside>
        </a>
    </section>
</section>
"""


cssColors: list[str] = """
--stateOld: #1AA260;
--interpOld: #990012;
--comOLD: #000072;
--preform: #571B7E;
--debateOld: #B87333;
--macroMakerDark: #2B2B2B;
--macroMakerLight: #1664AF;
--gogamesjackDark: #5865F2;
--gogamesjackLight: #E0E3FF;
--procrastinatorDark: #C940A2;
--procrastinatorLight: #FC77B8;
--pythonDark: #4886B9;
--pythonLight: #FFDA4D;
--javaDark: #f24c10;
--javaLight: #FFFFFF;
--norrixDark: #00264D;
--norrixLight: #99BCE4;
--csaDark: #1E293B;
--csaLight: #38BDF8;
--cspDark: #312E81;
--cspLight: #A5F3FC;
--cteDark: #b9da01;
--cteLight: #02BBB5;
--phyDark: #0F172A;
--phyLight: #FACC15;
--calcDark: #1D4ED8;
--calcLight: #DBEAFE;
--pcDark: #4C1D95;
--pcLight: #ded8fc;
--govDark: #1E3A8A;
--govLight: #FCA5A5;
--ushDark: #7C2D12;
--ushLight: #FEF3C7;
--langDark: #111827;
--langLight: #FDE68A;
--stateDark: #FDE68A;
--stateLight: #50C878;
--interpDark: #FED7AA;
--interpLight: #F67280;
--comDark: #67E8F9;
--comLight: #2554C7;
--preformDark: #4C0519;
--preformLight: #967BB6;
--debateDark: #14532D;
--debateLight: #E8A317;
"""


def getColors(css: str) -> dict[str, dict[str, str]]:
    colors: dict[str, dict[str, str]] = {}

    for color in css.strip().splitlines():
        singleArr: list[str] = color.strip("\t\n-;").split(":")
        dark: bool = singleArr[0].strip().endswith("Dark")
        singleArr[0] = singleArr[0].strip().removesuffix("Light").removesuffix("Dark")
        if not singleArr[0] in colors:
            colors[singleArr[0]] = {}
        colors[singleArr[0]]["Dark" if dark else "Light"] = singleArr[1]

    return colors


def getCards(html: str, css: str) -> dict[str, list[dict[str, str | bool]]]:
    cards: dict[str, list[dict[str, str | bool]]] = {}
    colors: dict[str, dict[str, str]] = getColors(cssColors)
    for casing in html.split('largeCase">\n')[1:]:
        sectionName: str = casing.split('unselectable">')[1].split("</h2")[0]
        cards[sectionName] = {}

    return cards


def main() -> None:
    cards: dict[str, list[dict[str, str | bool]]] = getCards(html, cssColors)
    printDic(cards)


if __name__ == "__main__":
    main()
