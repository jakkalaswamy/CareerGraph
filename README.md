# CareerGraph

CareerGraph is a graph database application that helps users explore suitable career paths based on their current skills, projects, and relationships between skills and career roles.

The application is backed by CognoDB and uses the official Neo4j Python driver with openCypher.

---

## Problem Statement

Choosing a suitable software career can be difficult because a person's skills, projects, and possible career roles are connected.

CareerGraph models these connections using a graph database and allows users to explore:

- Current skills
- Projects
- Career roles
- Required skills for each role
- Matching percentage
- Missing skills
- Learning roadmap
- Graph relationships between projects, skills and roles

---

## Why a Graph Database?

CareerGraph involves relationships between users, skills, projects and career roles.

A graph database is suitable because the important questions are about connections between these entities.

For example:

User → has skill → Skill

User → built → Project

Project → uses skill → Skill

Career Role → requires → Skill

These relationships can be traversed directly using Cypher.

This makes graph traversal and relationship-based career exploration natural for the application compared with representing the same connected information across multiple relational tables.

---

## Technology Stack

### Backend

- Python
- FastAPI
- Neo4j Python Driver

### Database

- CognoDB
- openCypher
- Bolt protocol

### Frontend

- HTML
- CSS
- JavaScript

---

## Graph Data Model

The main graph entities are:

- User
- Skill
- Project
- Role

Relationships include:

- `HAS_SKILL`
- `HAS_PROJECT` / `BUILT`
- `USES_SKILL`
- `REQUIRES`

### Graph Structure

```text
                 ┌──────────────┐
                 │     User     │
                 └──────┬───────┘
                        │
                  HAS_SKILL
                        │
                        ▼
                 ┌──────────────┐
                 │    Skill     │
                 └──────┬───────┘
                        ▲
                        │ REQUIRES
                        │
                 ┌──────┴───────┐
                 │     Role     │
                 └──────────────┘


                 ┌──────────────┐
                 │     User     │
                 └──────┬───────┘
                        │
                  HAS_PROJECT
                        │
                        ▼
                 ┌──────────────┐
                 │   Project    │
                 └──────┬───────┘
                        │
                   USES_SKILL
                        │
                        ▼
                 ┌──────────────┐
                 │    Skill     │
                 └──────────────┘
---


### 1. Clone the repository

```bash
git clone https://github.com/jakkalaswamy/CareerGraph.git
cd CareerGraph

### 2. Create a virtual environment

```bash
python -m venv .venv

### 3. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
COGNODB_URI=your_cognodb_uri
COGNODB_USERNAME=your_cognodb_username
COGNODB_PASSWORD=your_cognodb_password

### 6. Run the backend

```bash
python -m uvicorn backend.app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

---

## API Endpoints

| Endpoint | Description |
|---|---|
| `GET /` | Check whether the API is running |
| `GET /health` | Check database connection |
| `GET /roles` | Get all career roles |
| `GET /match/{user_name}` | Match user skills with career roles |
| `GET /recommend/{user_name}` | Get the best career recommendation |
| `GET /recommendations/{user_name}` | Get all career recommendations |
| `GET /roadmap/{user_name}/{role_name}` | Generate a learning roadmap |
| `GET /graph-insights/{user_name}` | Get graph-based career insights |

---

## Future Scope

- AI-based career recommendations
- Resume skill extraction
- Personalized learning paths
- More career roles and skills
- Job recommendation integration
- Advanced graph-based career analysis