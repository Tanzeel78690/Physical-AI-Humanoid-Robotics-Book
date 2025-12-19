---
id: 1
title: Establish Project Constitution for Robotics Book
stage: constitution
date: 2025-12-19
surface: agent
model: Gemini
feature: none
branch: main
user: 
command: /sp.constitution
labels: ["constitution", "setup", "robotics"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
tests:
 - none
---

## Prompt

/sp.constitution Project: Physical AI & Humanoid Robotics Book + Embedded RAG Chatbot
Tools: Claude Code + Spec-Kit Plus + Docusaurus + OpenAI Agents/ChatKit + FastAPI + Neon + Qdrant

Core Principles

High technical accuracy (ROS 2, Gazebo, Unity, NVIDIA Isaac, VLA).

Clear, practical explanations for CS/AI students.

Fully reproducible code labs and tutorials.

Strict adherence to Spec-Kit Plus structure and formatting.

Content optimized for RAG: clean chunking, precise headers, consistent terminology.

Key Standards

Book built with Docusaurus and deployed on GitHub Pages.

Structure: Intro → 4 Modules → Capstone → Glossary → References.

Each module includes concepts, workflows, code, and simulations.

Writing format: Markdown, validated code blocks, consistent diagrams.

RAG chatbot uses OpenAI Agents, FastAPI, Neon Postgres, Qdrant.

Chatbot Requirements

Answers only from book content (no hallucinations).

Supports user-selected text retrieval.

Hybrid semantic + keyword search.

Full backend setup documentation provided.

Constraints

Book length: 150–250 pages.

Min 10 hands-on labs.

All robotics API references must match latest official docs.

Chatbot must run locally and in production.

Docusaurus build must be error-free.

Success Criteria

Book deploys cleanly with complete modules and working code.

All tutorials run successfully in ROS 2, Gazebo, Isaac Sim.

Chatbot retrieves accurate answers >95% of the time.

Seamless integration of chatbot UI inside the book.

Entire system reproducible, stable, and aligned with specs.

## Response snapshot

I have successfully updated the project constitution based on your input.
- Created `.specify/memory/constitution.md` with the new principles and standards (Version 1.0.0).
- Updated `.specify/templates/plan-template.md` to include constitution-specific checks.
- Created a Prompt History Record (PHR) for this action.

## Outcome

- ✅ Impact: Established the foundational principles and standards for the project.
- 🧪 Tests: No tests were run.
- 📁 Files: Created the constitution and updated the plan template.
- 🔁 Next prompts: /sp.specify
- 🧠 Reflection: The process of updating the constitution and propagating the changes to the templates worked smoothly.

## Evaluation notes (flywheel)

- Failure modes observed: n/a
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
