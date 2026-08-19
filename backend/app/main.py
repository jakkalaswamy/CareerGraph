from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import test_connection, driver


app = FastAPI(title="CareerGraph API")


# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():
    return {
        "message": "CareerGraph API is running"
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
def health():

    try:

        return {
            "database": test_connection()
        }

    except Exception as e:

        return {
            "database": False,
            "error": str(e)
        }


# =========================================================
# GET ALL ROLES
# =========================================================

@app.get("/roles")
def get_roles():

    with driver.session() as session:

        result = session.run("""
            MATCH (r:Role)

            RETURN r.name AS role

            ORDER BY r.name
        """)

        return [
            record["role"]
            for record in result
        ]


# =========================================================
# MATCH CAREERS
# =========================================================

@app.get("/match/{user_name}")
def match_careers(user_name: str):

    user_name = user_name.strip()

    with driver.session() as session:

        result = session.run("""

            // =================================================
            // FIND USER SKILLS
            // =================================================

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            WITH
                u,
                collect(toLower(s.name)) AS user_skills


            // =================================================
            // FIND ROLES AND REQUIRED SKILLS
            // =================================================

            MATCH (r:Role)-[:REQUIRES]->(required:Skill)

            WITH
                r,
                user_skills,
                collect(required.name) AS required_skills


            // =================================================
            // CALCULATE MATCHED AND MISSING SKILLS
            // =================================================

            WITH
                r,
                user_skills,
                required_skills,

                [
                    skill IN required_skills
                    WHERE toLower(skill) IN user_skills
                ] AS matched_skills,

                [
                    skill IN required_skills
                    WHERE NOT toLower(skill) IN user_skills
                ] AS missing_skills


            // =================================================
            // RETURN RESULT
            // =================================================

            RETURN

                r.name AS role,

                size(matched_skills) AS matched,

                size(required_skills) AS total_required,

                missing_skills AS missing_skills,

                CASE

                    WHEN size(required_skills) = 0

                    THEN 0

                    ELSE round(
                        100.0 *
                        size(matched_skills) /
                        size(required_skills)
                    )

                END AS match_percentage


            ORDER BY match_percentage DESC

        """, user_name=user_name)

        records = [
            record.data()
            for record in result
        ]

        if not records:

            return {
                "message": "User not found"
            }

        return records


# =========================================================
# BEST CAREER
# =========================================================

@app.get("/recommend/{user_name}")
def recommend_career(user_name: str):

    user_name = user_name.strip()

    with driver.session() as session:

        result = session.run("""

            // =================================================
            // FIND USER SKILLS
            // =================================================

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            WITH
                u,
                collect(toLower(s.name)) AS user_skills


            // =================================================
            // FIND ROLE REQUIREMENTS
            // =================================================

            MATCH (r:Role)-[:REQUIRES]->(required:Skill)

            WITH
                r,
                user_skills,
                collect(required.name) AS required_skills


            // =================================================
            // CALCULATE MATCH
            // =================================================

            WITH
                r,
                user_skills,
                required_skills,

                [
                    skill IN required_skills
                    WHERE toLower(skill) IN user_skills
                ] AS matched_skills,

                [
                    skill IN required_skills
                    WHERE NOT toLower(skill) IN user_skills
                ] AS missing_skills


            RETURN

                r.name AS role,

                size(matched_skills) AS matched,

                size(required_skills) AS total_required,

                missing_skills AS missing_skills,

                CASE

                    WHEN size(required_skills) = 0

                    THEN 0

                    ELSE round(
                        100.0 *
                        size(matched_skills) /
                        size(required_skills)
                    )

                END AS match_percentage


            ORDER BY match_percentage DESC

            LIMIT 1

        """, user_name=user_name)

        record = result.single()

        if not record:

            return {
                "message": "User not found"
            }

        return {

            "user": user_name,

            "recommended_role":
                record["role"],

            "matched":
                record["matched"],

            "total_required":
                record["total_required"],

            "missing_skills":
                record["missing_skills"],

            "match_percentage":
                record["match_percentage"]
        }


# =========================================================
# ALL CAREER RECOMMENDATIONS
# =========================================================

@app.get("/recommendations/{user_name}")
def recommend_careers(user_name: str):

    user_name = user_name.strip()

    with driver.session() as session:

        result = session.run("""

            // =================================================
            // STEP 1: FIND USER
            // =================================================

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            WITH
                u,
                collect(toLower(s.name)) AS user_skills


            // =================================================
            // STEP 2: FIND ROLE REQUIREMENTS
            // =================================================

            MATCH (r:Role)-[:REQUIRES]->(required:Skill)

            WITH
                r,
                user_skills,
                collect(required.name) AS required_skills


            // =================================================
            // STEP 3: FIND MATCHED AND MISSING SKILLS
            // =================================================

            WITH
                r,
                user_skills,
                required_skills,

                [
                    skill IN required_skills
                    WHERE toLower(skill) IN user_skills
                ] AS matched_skills,

                [
                    skill IN required_skills
                    WHERE NOT toLower(skill) IN user_skills
                ] AS missing_skills


            // =================================================
            // STEP 4: CALCULATE MATCH PERCENTAGE
            // =================================================

            RETURN

                r.name AS role,

                size(matched_skills) AS matched,

                size(required_skills) AS total_required,

                missing_skills AS missing_skills,

                CASE

                    WHEN size(required_skills) = 0

                    THEN 0

                    ELSE round(
                        100.0 *
                        size(matched_skills) /
                        size(required_skills)
                    )

                END AS match_percentage


            ORDER BY match_percentage DESC

        """, user_name=user_name)

        records = [
            record.data()
            for record in result
        ]

        if not records:

            return {
                "message": "User not found"
            }

        return {

            "user": user_name,

            "recommendations": records
        }


# =========================================================
# LEARNING ROADMAP
# =========================================================

@app.get("/roadmap/{user_name}/{role_name}")
def get_learning_roadmap(
    user_name: str,
    role_name: str
):

    user_name = user_name.strip()
    role_name = role_name.strip()

    with driver.session() as session:

        result = session.run("""

            // =================================================
            // FIND USER'S CURRENT SKILLS
            // =================================================

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            WITH
                u,
                collect(s.name) AS user_skills


            // =================================================
            // FIND SELECTED ROLE
            // =================================================

            MATCH (r:Role)-[:REQUIRES]->(required:Skill)

            WHERE toLower(r.name) = toLower($role_name)

            WITH
                r,
                user_skills,
                collect(required.name) AS required_skills


            // =================================================
            // FIND MISSING SKILLS
            // =================================================

            RETURN

                r.name AS role,

                user_skills,

                required_skills,

                [
                    skill IN required_skills

                    WHERE NOT any(
                        current IN user_skills

                        WHERE
                            toLower(current)
                            =
                            toLower(skill)
                    )

                ] AS missing_skills

        """,
        user_name=user_name,
        role_name=role_name)

        record = result.single()

        if not record:

            return {
                "message": "User or role not found"
            }

        missing_skills = record["missing_skills"]


        # =====================================================
        # LEARNING ROADMAP
        # =====================================================

        roadmap = {

            "Python": [

                "Learn Python fundamentals",

                "Practice functions, OOP and exception handling",

                "Learn file handling and modules",

                "Build Python projects"

            ],


            "SQL": [

                "Learn SQL fundamentals",

                "Practice SELECT, WHERE and GROUP BY",

                "Learn joins and subqueries",

                "Practice aggregation and window functions",

                "Solve SQL interview problems"

            ],


            "Git": [

                "Learn Git basics",

                "Learn add, commit and push",

                "Practice branching and merging",

                "Learn pull requests",

                "Use GitHub for real projects"

            ],


            "Machine Learning": [

                "Learn Machine Learning fundamentals",

                "Learn NumPy and Pandas",

                "Learn Scikit-learn",

                "Study regression and classification",

                "Learn model evaluation",

                "Build an end-to-end ML project"

            ],


            "React": [

                "Learn React fundamentals",

                "Learn components and props",

                "Learn state and hooks",

                "Learn routing",

                "Build a React project"

            ],


            "FastAPI": [

                "Learn FastAPI fundamentals",

                "Learn REST API concepts",

                "Build GET and POST APIs",

                "Learn request validation",

                "Connect FastAPI with Neo4j",

                "Build and deploy a FastAPI project"

            ],


            "JavaScript": [

                "Learn JavaScript fundamentals",

                "Learn DOM manipulation",

                "Learn events and asynchronous JavaScript",

                "Learn fetch and REST APIs",

                "Build JavaScript projects"

            ],


            "HTML": [

                "Learn HTML fundamentals",

                "Learn semantic HTML",

                "Learn forms and validation",

                "Build responsive web pages"

            ],


            "CSS": [

                "Learn CSS fundamentals",

                "Learn Flexbox and Grid",

                "Learn responsive design",

                "Build responsive interfaces"

            ],


            "Pandas": [

                "Learn Pandas Series and DataFrames",

                "Practice data cleaning",

                "Learn filtering and grouping",

                "Practice data analysis projects"

            ],


            "TensorFlow": [

                "Learn TensorFlow fundamentals",

                "Learn tensors and neural networks",

                "Build classification models",

                "Practice model training and evaluation"

            ],


            "Docker": [

                "Learn Docker fundamentals",

                "Learn images and containers",

                "Create a Dockerfile",

                "Containerize your application"

            ],


            "AWS": [

                "Learn AWS fundamentals",

                "Learn EC2 and S3",

                "Learn basic IAM concepts",

                "Deploy a simple application"

            ]

        }


        # =====================================================
        # BUILD LEARNING PLAN
        # =====================================================

        learning_plan = {}

        for skill in missing_skills:

            learning_plan[skill] = roadmap.get(

                skill,

                [

                    f"Learn {skill} fundamentals",

                    f"Practice {skill}",

                    f"Build a project using {skill}"

                ]

            )


        # =====================================================
        # RETURN ROADMAP
        # =====================================================

        return {

            "user":
                user_name,

            "role":
                record["role"],

            "current_skills":
                record["user_skills"],

            "required_skills":
                record["required_skills"],

            "missing_skills":
                missing_skills,

            "learning_plan":
                learning_plan

        }


# =========================================================
# GRAPH INSIGHTS
# =========================================================
#
# Returns:
#
# User
# Projects
# Skills
# Project Skills
# Career Roles
#
# This endpoint is used by the frontend
# View Graph Insights button.
# =========================================================

@app.get("/graph-insights/{user_name}")
def graph_insights(user_name: str):

    user_name = user_name.strip()

    with driver.session() as session:

        # =====================================================
        # 1. FIND USER
        # =====================================================

        user_result = session.run("""

            MATCH (u:User)

            WHERE toLower(u.name) = toLower($user_name)

            RETURN u.name AS user

        """, user_name=user_name)

        user_record = user_result.single()

        if not user_record:

            return {
                "message": "User not found"
            }


        # =====================================================
        # 2. GET USER'S CURRENT SKILLS
        # =====================================================

        skill_result = session.run("""

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            RETURN collect(DISTINCT s.name) AS skills

        """, user_name=user_name)

        skill_record = skill_result.single()

        skills = (

            skill_record["skills"]

            if skill_record

            else []

        )


        # =====================================================
        # 3. GET USER'S PROJECTS
        #
        # Supports:
        #
        # User -[:HAS_PROJECT]-> Project
        #
        # OR
        #
        # User -[:BUILT]-> Project
        # =====================================================

        project_result = session.run("""

            MATCH (u:User)

            WHERE toLower(u.name) = toLower($user_name)

            OPTIONAL MATCH
                (u)-[:HAS_PROJECT|BUILT]->(p:Project)

            RETURN collect(DISTINCT p.name) AS projects

        """, user_name=user_name)

        project_record = project_result.single()

        projects = (

            project_record["projects"]

            if project_record

            else []

        )


        projects = [

            project

            for project in projects

            if project is not None

        ]


        # =====================================================
        # 4. GET PROJECT SKILLS
        # =====================================================

        project_skill_result = session.run("""

            MATCH (u:User)

            WHERE toLower(u.name) = toLower($user_name)

            OPTIONAL MATCH
                (u)-[:HAS_PROJECT|BUILT]->(p:Project)
                -[:USES_SKILL]->(s:Skill)

            RETURN collect(DISTINCT s.name) AS project_skills

        """, user_name=user_name)

        project_skill_record = (
            project_skill_result.single()
        )

        project_skills = (

            project_skill_record["project_skills"]

            if project_skill_record

            else []

        )


        project_skills = [

            skill

            for skill in project_skills

            if skill is not None

        ]


        # =====================================================
        # 5. GET CAREER ROLES
        #
        # Roles are ranked according to how many
        # required skills the user currently has.
        # =====================================================

        role_result = session.run("""

            MATCH (u:User)-[:HAS_SKILL]->(s:Skill)

            WHERE toLower(u.name) = toLower($user_name)

            WITH
                u,
                collect(toLower(s.name)) AS user_skills


            MATCH (r:Role)-[:REQUIRES]->(required:Skill)

            WITH
                r,
                user_skills,
                collect(required.name) AS required_skills


            WITH
                r,
                user_skills,
                required_skills,

                size([

                    skill IN required_skills

                    WHERE
                        toLower(skill)
                        IN user_skills

                ]) AS matched


            RETURN
                r.name AS role


            ORDER BY matched DESC

        """, user_name=user_name)

        roles = [

            record["role"]

            for record in role_result

        ]


        # =====================================================
        # 6. RETURN GRAPH INSIGHTS
        # =====================================================

        return {

            "user":
                user_name,

            "projects":
                projects,

            "skills":
                skills,

            "project_skills":
                project_skills,

            "roles":
                roles

        }