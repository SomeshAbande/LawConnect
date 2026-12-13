# LawConnect – Contribution Guide

## 1. Introduction

This guide defines the development and collaboration standards for the LawConnect project.

All contributors should follow these guidelines.

## 2. Project Folder Responsibilities

| Folder | What Developers Should Add |
|---|---|
| frontend/ | HTML, CSS, JavaScript and images |
| backend/app/routes/ | Flask API endpoints |
| backend/app/models/ | Database models |
| backend/app/services/ | Application business logic |
| backend/app/rag/ | RAG implementation |
| backend/app/ai_models/ | AI model integrations |
| backend/app/utils/ | Reusable helper functions |
| uploads/ | Runtime uploaded files |
| data/ | Generated and processed data |
| docs/ | Project documentation |

## 3. Coding Guidelines

- Use meaningful filenames and variable names.
- Keep functions focused on a single responsibility.
- Avoid duplicating existing functionality.
- Add comments where logic is complex.
- Keep API routes separate from business logic.
- Never hardcode API keys or passwords.

## 4. Git Collaboration Guidelines

- Pull the latest changes before starting work.
- Create a separate branch for each feature or task.
- Use meaningful commit messages.
- Test your changes before committing.
- Do not directly modify another developer's unfinished work without coordination.
- Create a Pull Request for review before merging into main.

## 5. Documentation Guidelines

- Update the relevant documentation when implementing a feature.
- Document new APIs.
- Update database documentation when schemas change.
- Record major technical decisions.
- Update the progress tracker when task status changes.

## 6. Testing Guidelines

- Test your changes before submitting them.
- Check for existing functionality regressions.
- Verify API request and response formats.
- Do not commit untested experimental code as completed functionality.

## 7. Security Guidelines

- Never commit .env files.
- Never upload private API keys to GitHub.
- Protect user-uploaded legal documents.
- Validate uploaded files.
- Never expose confidential user information.

## 8. General Rule

Every contributor is responsible for maintaining clean, understandable and documented code.