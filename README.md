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
                 