<!--
Sync Impact Report:
- Version change: 0.0.0 → 1.0.0
- Added principles:
  - I. High Technical Accuracy
  - II. Clear and Practical Explanations
  - III. Reproducible Code
  - IV. Strict Structural Adherence
  - V. RAG-Optimized Content
- Added sections:
  - Key Standards & Requirements
  - Constraints & Success Criteria
- Templates requiring updates:
  - ⚠ .specify/templates/plan-template.md
  - ⚠ .specify/templates/spec-template.md
  - ⚠ .specify/templates/tasks-template.md
-->
# Physical AI & Humanoid Robotics Book + Embedded RAG Chatbot Constitution

## Core Principles

### I. High Technical Accuracy
Ensure all technical content, especially regarding ROS 2, Gazebo, Unity, NVIDIA Isaac, and VLA, is precise and up-to-date with official documentation.

### II. Clear and Practical Explanations
Prioritize clarity and practicality in all explanations, targeting an audience of computer science and AI students. Concepts should be broken down into digestible parts.

### III. Reproducible Code
All code labs, tutorials, and examples must be fully reproducible. This includes providing complete setup instructions, dependencies, and expected outputs.

### IV. Strict Structural Adherence
Strictly adhere to the Spec-Kit Plus structure and formatting guidelines for all documentation and code. Consistency is key to maintainability and readability.

### V. RAG-Optimized Content
Content must be optimized for Retrieval-Augmented Generation. This involves creating clean content chunks, using precise and hierarchical headers, and maintaining consistent terminology throughout the book.

## Key Standards & Requirements

The following standards and requirements are mandatory for the project:

**Platform and Tooling:**
- The book will be built using Docusaurus and deployed via GitHub Pages.
- The technology stack includes: Claude Code, Spec-Kit Plus, Docusaurus, OpenAI Agents/ChatKit, FastAPI, Neon (Postgres), and Qdrant.

**Content Structure:**
- The book is organized into: Introduction → 4 Modules → Capstone Project → Glossary → References.
- Each module must contain a mix of theoretical concepts, practical workflows, code examples, and simulation exercises.
- All content will be written in Markdown with validated code blocks and consistent diagramming styles.

**RAG Chatbot:**
- The chatbot must only source answers from the book's content to prevent hallucinations.
- It must support user-selected text retrieval and a hybrid search model (semantic + keyword).
- The backend, built with FastAPI, Neon, and Qdrant, must be fully documented for both local and production setup.

## Constraints & Success Criteria

**Constraints:**
- The final book should be between 150 and 250 pages.
- A minimum of 10 hands-on labs must be included.
- All robotics API references must be validated against the latest official documentation.
- The chatbot must be deployable both locally and in a production environment.
- The Docusaurus build must be clean and error-free.

**Success Criteria:**
- The book deploys successfully with all modules complete and code examples working.
- All tutorials are verified to run successfully in ROS 2, Gazebo, and NVIDIA Isaac Sim.
- The chatbot achieves an accuracy of >95% in retrieving relevant answers from the text.
- The chatbot UI is seamlessly integrated within the Docusaurus site.
- The entire system is reproducible, stable, and strictly aligned with all specifications.

## Governance

- This Constitution is the authoritative source of truth for project principles and standards. It supersedes all other practices and guidelines.
- Any amendments to this Constitution require documentation, a clear rationale, and an approved migration plan.
- All contributions, code reviews, and pull requests must verify compliance with the principles outlined herein. Any deviation must be explicitly justified and approved.

**Version**: 1.0.0 | **Ratified**: 2025-12-19 | **Last Amended**: 2025-12-19