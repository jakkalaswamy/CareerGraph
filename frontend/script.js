let careerData = [];
let currentUser = "";


// ======================================================
// FIND CAREER
// ======================================================

async function findCareer() {

    const usernameInput = document.getElementById("username");

    if (!usernameInput) {
        console.error("Username input not found");
        return;
    }

    let username = usernameInput.value.trim();

    if (username === "") {
        alert("Please enter your name");
        return;
    }

    username =
        username.charAt(0).toUpperCase() +
        username.slice(1).toLowerCase();

    currentUser = username;

    const result = document.getElementById("result");

    if (!result) {
        console.error("Result element not found");
        return;
    }

    result.innerHTML = `
        <div class="loading">
            <p>Finding your best career paths...</p>
        </div>
    `;

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/recommendations/${encodeURIComponent(username)}`
        );

        if (!response.ok) {
            throw new Error(`Server returned ${response.status}`);
        }

        const data = await response.json();

        console.log("Career API response:", data);

        if (
            !data.recommendations ||
            !Array.isArray(data.recommendations) ||
            data.recommendations.length === 0
        ) {

            result.innerHTML = `
                <div class="error">
                    <p>
                        ${data.message || "No career recommendations found."}
                    </p>
                </div>
            `;

            return;
        }

        careerData = data.recommendations;

        displayRecommendations();

    } catch (error) {

        console.error("CareerGraph error:", error);

        result.innerHTML = `
            <div class="error">

                <h3>
                    Unable to connect to CareerGraph API
                </h3>

                <p>
                    Please make sure your FastAPI backend
                    is running on port 8000.
                </p>

                <p>
                    Error: ${error.message}
                </p>

            </div>
        `;
    }
}


// ======================================================
// DISPLAY CAREER RECOMMENDATIONS
// ======================================================

function displayRecommendations() {

    const result = document.getElementById("result");

    if (!result) {
        console.error("Result element not found");
        return;
    }

    let html = `

        <div class="content-header">

            <h1>
                Career Recommendations
            </h1>

            <p>
                Based on your current skills
            </p>

            <button
                type="button"
                class="graph-btn"
                onclick="viewGraphInsights()">

                View Graph Insights

            </button>

        </div>

    `;


    careerData.forEach((career, index) => {

        const missingSkills =
            Array.isArray(career.missing_skills) &&
            career.missing_skills.length > 0
                ? career.missing_skills.join(", ")
                : "None";

        const matchPercentage =
            Number(career.match_percentage) || 0;

        const matched =
            career.matched ?? 0;

        const totalRequired =
            career.total_required ?? 0;


        html += `

            <div class="career-card">

                <div class="career-header">

                    <h3>
                        ${index + 1}. ${career.role}
                    </h3>

                    <span class="match-badge">
                        ${matchPercentage}%
                    </span>

                </div>


                <p>
                    <b>Match:</b>
                    ${matchPercentage}%
                </p>


                <div class="progress-bar">

                    <div
                        class="progress-fill"
                        style="width: ${matchPercentage}%">
                    </div>

                </div>


                <p>
                    <b>Skills:</b>
                    ${matched}/${totalRequired}
                </p>


                <p>
                    <b>Missing Skills:</b>
                    ${missingSkills}
                </p>


                <div class="career-actions">

                    <button
                        type="button"
                        class="compare-btn"
                        onclick="compareCareer(${index})">

                        Compare Career

                    </button>


                    <button
                        type="button"
                        class="roadmap-btn"
                        onclick="viewRoadmap('${escapeQuotes(career.role)}')">

                        View Learning Roadmap

                    </button>

                </div>

            </div>

        `;
    });


    html += `
        <div id="comparison"></div>
    `;


    result.innerHTML = html;
}


// ======================================================
// GRAPH INSIGHTS
// ======================================================

async function viewGraphInsights() {

    const result = document.getElementById("result");

    if (!result) {
        return;
    }

    if (!currentUser) {

        alert("Please find your career first.");

        return;
    }


    result.innerHTML = `

        <div class="loading">

            <p>
                Loading your career graph insights...
            </p>

        </div>

    `;


    try {

        const response = await fetch(
            `http://127.0.0.1:8000/graph-insights/${encodeURIComponent(currentUser)}`
        );


        if (!response.ok) {

            throw new Error(
                `Server returned ${response.status}`
            );

        }


        const data = await response.json();


        console.log(
            "Graph Insights API response:",
            data
        );


        if (data.message) {

            result.innerHTML = `

                <div class="error">

                    <p>
                        ${data.message}
                    </p>

                    <button
                        type="button"
                        class="back-btn"
                        onclick="displayRecommendations()">

                        ← Back to Recommendations

                    </button>

                </div>

            `;

            return;
        }


        displayGraphInsights(data);


    } catch (error) {

        console.error(
            "Graph Insights error:",
            error
        );


        result.innerHTML = `

            <div class="error">

                <h3>
                    Unable to load Graph Insights
                </h3>

                <p>
                    Please make sure the CareerGraph backend
                    is running on port 8000.
                </p>

                <p>
                    Error: ${error.message}
                </p>


                <button
                    type="button"
                    class="back-btn"
                    onclick="displayRecommendations()">

                    ← Back to Recommendations

                </button>

            </div>

        `;
    }
}


// ======================================================
// DISPLAY GRAPH INSIGHTS
// ======================================================

function displayGraphInsights(data) {

    const result = document.getElementById("result");

    if (!result) {
        return;
    }


    const projects =
        Array.isArray(data.projects)
            ? data.projects
            : [];


    const projectSkills =
        Array.isArray(data.project_skills)
            ? data.project_skills
            : [];


    const roles =
        Array.isArray(data.roles)
            ? data.roles
            : Array.isArray(data.career_roles)
                ? data.career_roles
                : [];


    const skills =
        Array.isArray(data.skills)
            ? data.skills
            : Array.isArray(data.project_skills)
                ? data.project_skills
                : [];


    let html = `

        <div class="graph-insights-card">

            <button
                type="button"
                class="back-btn"
                onclick="displayRecommendations()">

                ← Back to Recommendations

            </button>


            <div class="content-header">

                <h1>
                    Career Graph Insights
                </h1>

                <p>
                    Explore your skills, projects and career paths
                </p>

            </div>


            <div class="graph-user">

                <h2>
                    ${data.user || currentUser}
                </h2>

                <p>
                    Your CareerGraph profile
                </p>

            </div>


            <div class="insight-grid">

                <div class="insight-box">

                    <h3>
                        Projects
                    </h3>

                    <div class="insight-number">
                        ${projects.length}
                    </div>

                    <p>
                        Projects connected to your profile
                    </p>

                </div>


                <div class="insight-box">

                    <h3>
                        Skills
                    </h3>

                    <div class="insight-number">
                        ${skills.length}
                    </div>

                    <p>
                        Skills found in your graph
                    </p>

                </div>


                <div class="insight-box">

                    <h3>
                        Career Roles
                    </h3>

                    <div class="insight-number">
                        ${roles.length}
                    </div>

                    <p>
                        Career paths connected to you
                    </p>

                </div>

            </div>


            <div class="graph-section">

                <h2>
                    Your Skills
                </h2>

                <div class="tag-container">

    `;


    if (skills.length > 0) {

        skills.forEach(skill => {

            html += `
                <span class="skill-tag">
                    ${skill}
                </span>
            `;

        });

    } else {

        html += `
            <p>No skills found.</p>
        `;

    }


    html += `

                </div>

            </div>


            <div class="graph-section">

                <h2>
                    Your Projects
                </h2>

                <div class="project-list">

    `;


    if (projects.length > 0) {

        projects.forEach(project => {

            html += `
                <div class="graph-item">

                    <h3>
                        ${project}
                    </h3>

                </div>
            `;

        });

    } else {

        html += `
            <p>No projects found.</p>
        `;

    }


    html += `

                </div>

            </div>


            <div class="graph-section">

                <h2>
                    Connected Career Roles
                </h2>

                <div class="role-list">

    `;


    if (roles.length > 0) {

        roles.forEach(role => {

            html += `
                <div class="graph-item">

                    <h3>
                        ${role}
                    </h3>

                </div>
            `;

        });

    } else {

        html += `
            <p>No career roles found.</p>
        `;

    }


    html += `

                </div>

            </div>


            <div class="graph-section">

                <h2>
                    Project Skills
                </h2>

    `;


    if (projectSkills.length > 0) {

        html += `
            <div class="project-skill-list">
        `;


        projectSkills.forEach(item => {

            html += `
                <div class="graph-item">

                    <p>
                        ${item}
                    </p>

                </div>
            `;

        });


        html += `
            </div>
        `;

    } else {

        html += `
            <p>
                Project skill relationships are available
                in the CareerGraph database.
            </p>
        `;

    }


    html += `

            </div>

        </div>

    `;


    result.innerHTML = html;


    result.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}


// ======================================================
// COMPARE CAREER
// ======================================================

function compareCareer(index) {

    if (
        !careerData ||
        careerData.length === 0
    ) {

        alert("Please find your career first.");

        return;
    }


    const selectedCareer =
        careerData[index];


    if (!selectedCareer) {

        console.error(
            "Career not found:",
            index
        );

        return;
    }


    const comparison =
        document.getElementById("comparison");


    if (!comparison) {

        console.error(
            "Comparison container not found"
        );

        return;
    }


    const missingSkills =
        Array.isArray(selectedCareer.missing_skills)
            ? selectedCareer.missing_skills
            : [];


    let html = `

        <div class="comparison-card">

            <h2>
                Career Comparison
            </h2>


            <div class="comparison-grid">

                <div class="comparison-column">

                    <h3>
                        ${selectedCareer.role}
                    </h3>


                    <div class="comparison-score">
                        ${selectedCareer.match_percentage}%
                    </div>


                    <p>
                        <b>Matched Skills:</b>
                        ${selectedCareer.matched}/
                        ${selectedCareer.total_required}
                    </p>


                    <p>
                        <b>Missing Skills:</b>
                        ${
                            missingSkills.length > 0
                                ? missingSkills.join(", ")
                                : "None"
                        }
                    </p>

                </div>


                <div class="comparison-column">

                    <h3>
                        Other Career
                    </h3>


                    <select
                        id="compareSelect"
                        onchange="updateComparison(${index})">

                        <option value="">
                            Select another career
                        </option>

                        ${
                            careerData
                                .map((career, i) => {

                                    if (i === index) {
                                        return "";
                                    }

                                    return `
                                        <option value="${i}">
                                            ${career.role}
                                        </option>
                                    `;

                                })
                                .join("")
                        }

                    </select>


                    <div id="secondCareer">

                        <p>
                            Select another career to compare.
                        </p>

                    </div>

                </div>

            </div>

        </div>

    `;


    comparison.innerHTML = html;


    comparison.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}


// ======================================================
// UPDATE CAREER COMPARISON
// ======================================================

function updateComparison(firstIndex) {

    const select =
        document.getElementById("compareSelect");

    const secondCareerBox =
        document.getElementById("secondCareer");


    if (!select || !secondCareerBox) {
        return;
    }


    if (select.value === "") {

        secondCareerBox.innerHTML = `
            <p>
                Select another career to compare.
            </p>
        `;

        return;
    }


    const secondIndex =
        parseInt(select.value);


    const firstCareer =
        careerData[firstIndex];

    const secondCareer =
        careerData[secondIndex];


    if (!firstCareer || !secondCareer) {
        return;
    }


    const secondMissingSkills =
        Array.isArray(secondCareer.missing_skills)
            ? secondCareer.missing_skills
            : [];


    let comparisonMessage = "";


    if (
        firstCareer.match_percentage >
        secondCareer.match_percentage
    ) {

        comparisonMessage = `
            You currently match
            <b>${firstCareer.role}</b>
            better.
        `;

    } else if (
        firstCareer.match_percentage <
        secondCareer.match_percentage
    ) {

        comparisonMessage = `
            You currently match
            <b>${secondCareer.role}</b>
            better.
        `;

    } else {

        comparisonMessage = `
            Both careers currently have
            the same match percentage.
        `;

    }


    secondCareerBox.innerHTML = `

        <h3>
            ${secondCareer.role}
        </h3>


        <div class="comparison-score">
            ${secondCareer.match_percentage}%
        </div>


        <p>
            <b>Matched Skills:</b>
            ${secondCareer.matched}/
            ${secondCareer.total_required}
        </p>


        <p>
            <b>Missing Skills:</b>
            ${
                secondMissingSkills.length > 0
                    ? secondMissingSkills.join(", ")
                    : "None"
            }
        </p>


        <hr>


        <p>
            ${comparisonMessage}
        </p>

    `;
}


// ======================================================
// VIEW LEARNING ROADMAP
// ======================================================

async function viewRoadmap(roleName) {

    const result =
        document.getElementById("result");

    if (!result) {
        return;
    }

    if (!currentUser) {

        alert("Please find your career first.");

        return;
    }


    result.innerHTML = `

        <div class="loading">

            <p>
                Generating your learning roadmap...
            </p>

        </div>

    `;


    try {

        const response = await fetch(
            `http://127.0.0.1:8000/roadmap/${encodeURIComponent(currentUser)}/${encodeURIComponent(roleName)}`
        );


        if (!response.ok) {

            throw new Error(
                `Server returned ${response.status}`
            );

        }


        const data =
            await response.json();


        console.log(
            "Roadmap API response:",
            data
        );


        if (data.message) {

            result.innerHTML = `

                <div class="error">

                    <p>
                        ${data.message}
                    </p>

                    <button
                        type="button"
                        class="back-btn"
                        onclick="displayRecommendations()">

                        ← Back to Recommendations

                    </button>

                </div>

            `;

            return;
        }


        displayRoadmap(data);


    } catch (error) {

        console.error(
            "Roadmap error:",
            error
        );

        result.innerHTML = `

            <div class="error">

                <h3>
                    Unable to load roadmap
                </h3>

                <p>
                    Please make sure the CareerGraph backend
                    is running on port 8000.
                </p>

                <p>
                    Error: ${error.message}
                </p>

                <button
                    type="button"
                    class="back-btn"
                    onclick="displayRecommendations()">

                    ← Back to Recommendations

                </button>

            </div>

        `;

    }
}


// ======================================================
// DISPLAY LEARNING ROADMAP
// ======================================================

function displayRoadmap(data) {

    const result =
        document.getElementById("result");

    if (!result) {
        console.error("Result element not found");
        return;
    }


    const currentSkills =
        Array.isArray(data.current_skills)
            ? data.current_skills
            : [];


    const requiredSkills =
        Array.isArray(data.required_skills)
            ? data.required_skills
            : [];


    const missingSkills =
        Array.isArray(data.missing_skills)
            ? data.missing_skills
            : [];


    const learningPlan =
        data.learning_plan || {};


    let html = `

        <div class="roadmap-card">

            <button
                type="button"
                class="back-btn"
                onclick="displayRecommendations()">

                ← Back to Recommendations

            </button>


            <div class="content-header">

                <h1>
                    Learning Roadmap
                </h1>

                <p>
                    Build the missing skills required
                    for your target career.
                </p>

            </div>


            <div class="roadmap-summary">

                <h2>
                    Target Role
                </h2>

                <p>
                    <b>
                        ${data.role || "Unknown"}
                    </b>
                </p>


                <h3>
                    Your Current Skills
                </h3>

                <p>
                    ${
                        currentSkills.length > 0
                            ? currentSkills.join(", ")
                            : "None"
                    }
                </p>


                <h3>
                    Required Skills
                </h3>

                <p>
                    ${
                        requiredSkills.length > 0
                            ? requiredSkills.join(", ")
                            : "None"
                    }
                </p>


                <h3>
                    Missing Skills
                </h3>

    `;


    if (missingSkills.length > 0) {

        html += `
            <ul>
        `;

        missingSkills.forEach(skill => {

            html += `
                <li>
                    ${skill}
                </li>
            `;

        });

        html += `
            </ul>
        `;

    } else {

        html += `
            <p>
                You currently have all required skills
                for this role.
            </p>
        `;

    }


    html += `

            </div>


            <div class="roadmap-learning">

                <h2>
                    Recommended Learning Path
                </h2>

    `;


    const planSkills =
        Object.keys(learningPlan);


    if (planSkills.length === 0) {

        html += `

            <div class="learning-skill">

                <h3>
                    You're ready!
                </h3>

                <p>
                    No missing skills were found
                    for this career role.
                </p>

            </div>

        `;

    } else {

        planSkills.forEach(skill => {

            html += `

                <div class="learning-skill">

                    <h3>
                        ${skill}
                    </h3>

                    <ol>

            `;


            if (
                Array.isArray(
                    learningPlan[skill]
                )
            ) {

                learningPlan[skill].forEach(step => {

                    html += `
                        <li>
                            ${step}
                        </li>
                    `;

                });

            }


            html += `

                    </ol>

                </div>

            `;

        });

    }


    html += `

            </div>

        </div>

    `;


    result.innerHTML = html;


    result.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}


// ======================================================
// ESCAPE QUOTES
// ======================================================

function escapeQuotes(text) {

    if (!text) {
        return "";
    }

    return String(text)
        .replace(/\\/g, "\\\\")
        .replace(/'/g, "\\'");
}


// ======================================================
// ENTER KEY SUPPORT
// ======================================================

document.addEventListener(
    "DOMContentLoaded",
    function () {

        const usernameInput =
            document.getElementById("username");

        if (usernameInput) {

            usernameInput.addEventListener(
                "keypress",
                function (event) {

                    if (event.key === "Enter") {

                        event.preventDefault();

                        findCareer();

                    }

                }
            );

        }

    }
);


// ======================================================
// MAKE FUNCTIONS AVAILABLE TO HTML
// ======================================================

window.findCareer =
    findCareer;

window.displayRecommendations =
    displayRecommendations;

window.compareCareer =
    compareCareer;

window.updateComparison =
    updateComparison;

window.viewRoadmap =
    viewRoadmap;

window.displayRoadmap =
    displayRoadmap;

window.viewGraphInsights =
    viewGraphInsights;

window.displayGraphInsights =
    displayGraphInsights;