---
id: 1
title: Create Physical AI Robotics Book Constitution
stage: constitution
date: 2025-12-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: AL-KAREEM ENTERPRISE
command: /sp.constitution
labels: [constitution, robotics, ai, book, rag]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

```
Project: Physical AI & Humanoid Robotics Book + Embedded RAG Chatbot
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
```

## Response snapshot

Created the Physical AI & Humanoid Robotics Book Constitution with six core principles: Technical Accuracy and Precision, Educational Clarity for CS/AI Students, Reproducibility and Practical Labs, RAG-Optimized Content Structure, Spec-Kit Plus Adherence, and Seamless Integration Architecture. Added Technical Standards and Development Workflow sections covering book production, chatbot performance, code quality, content creation, and quality assurance. Established governance rules for the project.

## Outcome

- ✅ Impact: Created foundational constitution document for the Physical AI & Humanoid Robotics Book project
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Proceed with feature specification and planning
- 🧠 Reflection: Constitution captures all key requirements from the user input with structured principles and governance

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification based on constitution