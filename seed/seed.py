from backend.app.database import driver


def seed_database():

    with driver.session() as session:

        session.run("""
        // =========================
        // USER
        // =========================

        MERGE (u:User {id: $user_id})
        SET u.name = $name


        // =========================
        // SKILLS
        // =========================

        MERGE (python:Skill {name: "Python"})
        MERGE (sql:Skill {name: "SQL"})
        MERGE (git:Skill {name: "Git"})
        MERGE (react:Skill {name: "React"})
        MERGE (fastapi:Skill {name: "FastAPI"})
        MERGE (ml:Skill {name: "Machine Learning"})
        MERGE (javascript:Skill {name: "JavaScript"})
        MERGE (html:Skill {name: "HTML"})
        MERGE (css:Skill {name: "CSS"})
        MERGE (java:Skill {name: "Java"})
        MERGE (cpp:Skill {name: "C++"})
        MERGE (docker:Skill {name: "Docker"})
        MERGE (aws:Skill {name: "AWS"})
        MERGE (tensorflow:Skill {name: "TensorFlow"})
        MERGE (pandas:Skill {name: "Pandas"})


        // =========================
        // ROLES
        // =========================

        MERGE (swe:Role {name: "Software Engineer"})

        MERGE (ml_engineer:Role {
            name: "Machine Learning Engineer"
        })

        MERGE (data_scientist:Role {
            name: "Data Scientist"
        })

        MERGE (data_analyst:Role {
            name: "Data Analyst"
        })

        MERGE (backend:Role {
            name: "Backend Developer"
        })

        MERGE (frontend:Role {
            name: "Frontend Developer"
        })

        MERGE (fullstack:Role {
            name: "Full Stack Developer"
        })

        MERGE (ai_engineer:Role {
            name: "AI Engineer"
        })

        MERGE (devops:Role {
            name: "DevOps Engineer"
        })

        MERGE (python_dev:Role {
            name: "Python Developer"
        })


        // =========================
        // USER SKILLS
        // =========================

        MERGE (u)-[:HAS_SKILL]->(python)
        MERGE (u)-[:HAS_SKILL]->(sql)
        MERGE (u)-[:HAS_SKILL]->(git)


        // =========================
        // USER PROJECTS
        // =========================

        MERGE (smartkart:Project {
            name: "SmartKart"
        })

        SET smartkart.description =
            "E-Commerce web application"

        MERGE (prediction:Project {
            name: "Student Performance Prediction"
        })

        SET prediction.description =
            "Machine learning prediction application"

        MERGE (u)-[:BUILT]->(smartkart)
        MERGE (u)-[:BUILT]->(prediction)


        // =========================
        // PROJECT SKILLS
        // =========================

        MERGE (smartkart)-[:USES_SKILL]->(react)
        MERGE (smartkart)-[:USES_SKILL]->(fastapi)
        MERGE (smartkart)-[:USES_SKILL]->(javascript)

        MERGE (prediction)-[:USES_SKILL]->(python)
        MERGE (prediction)-[:USES_SKILL]->(ml)
        MERGE (prediction)-[:USES_SKILL]->(pandas)
        MERGE (prediction)-[:USES_SKILL]->(tensorflow)


        // =========================
        // USER TARGETS
        // =========================

        MERGE (u)-[:TARGETS]->(swe)
        MERGE (u)-[:TARGETS]->(ml_engineer)


        // =========================
        // SOFTWARE ENGINEER
        // =========================

        MERGE (swe)-[:REQUIRES]->(python)
        MERGE (swe)-[:REQUIRES]->(sql)
        MERGE (swe)-[:REQUIRES]->(git)
        MERGE (swe)-[:REQUIRES]->(cpp)
        MERGE (swe)-[:REQUIRES]->(java)


        // =========================
        // ML ENGINEER
        // =========================

        MERGE (ml_engineer)-[:REQUIRES]->(python)
        MERGE (ml_engineer)-[:REQUIRES]->(ml)
        MERGE (ml_engineer)-[:REQUIRES]->(pandas)
        MERGE (ml_engineer)-[:REQUIRES]->(tensorflow)
        MERGE (ml_engineer)-[:REQUIRES]->(git)


        // =========================
        // DATA SCIENTIST
        // =========================

        MERGE (data_scientist)-[:REQUIRES]->(python)
        MERGE (data_scientist)-[:REQUIRES]->(sql)
        MERGE (data_scientist)-[:REQUIRES]->(pandas)
        MERGE (data_scientist)-[:REQUIRES]->(ml)


        // =========================
        // DATA ANALYST
        // =========================

        MERGE (data_analyst)-[:REQUIRES]->(sql)
        MERGE (data_analyst)-[:REQUIRES]->(python)
        MERGE (data_analyst)-[:REQUIRES]->(pandas)


        // =========================
        // BACKEND DEVELOPER
        // =========================

        MERGE (backend)-[:REQUIRES]->(python)
        MERGE (backend)-[:REQUIRES]->(fastapi)
        MERGE (backend)-[:REQUIRES]->(sql)
        MERGE (backend)-[:REQUIRES]->(git)


        // =========================
        // FRONTEND DEVELOPER
        // =========================

        MERGE (frontend)-[:REQUIRES]->(html)
        MERGE (frontend)-[:REQUIRES]->(css)
        MERGE (frontend)-[:REQUIRES]->(javascript)
        MERGE (frontend)-[:REQUIRES]->(react)
        MERGE (frontend)-[:REQUIRES]->(git)


        // =========================
        // FULL STACK DEVELOPER
        // =========================

        MERGE (fullstack)-[:REQUIRES]->(html)
        MERGE (fullstack)-[:REQUIRES]->(css)
        MERGE (fullstack)-[:REQUIRES]->(javascript)
        MERGE (fullstack)-[:REQUIRES]->(react)
        MERGE (fullstack)-[:REQUIRES]->(python)
        MERGE (fullstack)-[:REQUIRES]->(sql)
        MERGE (fullstack)-[:REQUIRES]->(git)


        // =========================
        // AI ENGINEER
        // =========================

        MERGE (ai_engineer)-[:REQUIRES]->(python)
        MERGE (ai_engineer)-[:REQUIRES]->(ml)
        MERGE (ai_engineer)-[:REQUIRES]->(tensorflow)
        MERGE (ai_engineer)-[:REQUIRES]->(fastapi)
        MERGE (ai_engineer)-[:REQUIRES]->(git)


        // =========================
        // DEVOPS ENGINEER
        // =========================

        MERGE (devops)-[:REQUIRES]->(git)
        MERGE (devops)-[:REQUIRES]->(docker)
        MERGE (devops)-[:REQUIRES]->(aws)
        MERGE (devops)-[:REQUIRES]->(python)


        // =========================
        // PYTHON DEVELOPER
        // =========================

        MERGE (python_dev)-[:REQUIRES]->(python)
        MERGE (python_dev)-[:REQUIRES]->(sql)
        MERGE (python_dev)-[:REQUIRES]->(git)
        MERGE (python_dev)-[:REQUIRES]->(fastapi)


        // =========================
        // COMPANIES
        // =========================

        MERGE (google:Company {name: "Google"})
        MERGE (microsoft:Company {name: "Microsoft"})
        MERGE (amazon:Company {name: "Amazon"})
        MERGE (tcs:Company {name: "TCS"})
        MERGE (infosys:Company {name: "Infosys"})


        // =========================
        // COMPANY RELATIONSHIPS
        // =========================

        MERGE (swe)-[:OFFERED_BY]->(google)
        MERGE (swe)-[:OFFERED_BY]->(microsoft)
        MERGE (swe)-[:OFFERED_BY]->(amazon)

        MERGE (ml_engineer)-[:OFFERED_BY]->(google)
        MERGE (ml_engineer)-[:OFFERED_BY]->(amazon)

        MERGE (data_scientist)-[:OFFERED_BY]->(google)
        MERGE (data_scientist)-[:OFFERED_BY]->(amazon)

        MERGE (backend)-[:OFFERED_BY]->(microsoft)
        MERGE (backend)-[:OFFERED_BY]->(amazon)

        MERGE (fullstack)-[:OFFERED_BY]->(microsoft)
        MERGE (fullstack)-[:OFFERED_BY]->(tcs)

        MERGE (devops)-[:OFFERED_BY]->(amazon)
        MERGE (devops)-[:OFFERED_BY]->(microsoft)

        MERGE (python_dev)-[:OFFERED_BY]->(tcs)
        MERGE (python_dev)-[:OFFERED_BY]->(infosys)
        """ ,
        user_id="user-001",
        name="Alex"
        )

    print("CareerGraph database seeded successfully.")


if __name__ == "__main__":
    seed_database()
    driver.close()