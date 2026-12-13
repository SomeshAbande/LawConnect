# LawConnect – Development Setup Guide

## 1. Prerequisites

Install the following software:

- Python 3
- Visual Studio Code or Google Antigravity
- Git
- Web Browser

## 2. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd LawConnect
```

## 3. Create Virtual Environment

```powershell
python -m venv .venv
```

## 4. Activate Virtual Environment (Windows)

```powershell
.venv\Scripts\activate
```

## 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

## 6. Environment Configuration

Create a `.env` file in the project root.

Add the required configuration variables.

Never share real API keys or passwords.

## 7. Run the Flask Backend

```powershell
cd backend
python run.py
```

## 8. Access the Application

Local development URL:

http://127.0.0.1:5000

## 9. Stop the Server

Press Ctrl + C in the terminal.

## 10. Important Notes

- Activate the virtual environment before running Python commands.
- Install new Python dependencies inside the virtual environment.
- Update requirements.txt after adding dependencies.
- Never commit .env or private user documents to GitHub.
- Check the README.md for general project information.