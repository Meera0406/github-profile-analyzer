# GitHub Profile Analyzer

A Python application that fetches and displays GitHub user profile information using the GitHub REST API.

## 📌 Features

* Fetch GitHub user profile details
* Display:

  * Name
  * Username
  * Bio
  * Company
  * Location
  * Followers
  * Following
  * Public Repositories
  * Account Creation Date
  * Profile URL
* Handle invalid GitHub usernames
* Gracefully handle network errors
* Uses environment variables for configuration
* Clean and modular project structure

## 🛠️ Tech Stack

* Python 3
* Requests
* GitHub REST API
* python-dotenv

## 📂 Project Structure

```text
github-profile-analyzer/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── github_service.py
│   ├── main.py
│   └── utils.py
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
└── venv/
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Meera0406/github-profile-analyzer.git
```

Navigate to the project:

```bash
cd github-profile-analyzer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
python -m app.main
```

Example:

```text
Enter GitHub username: Meera0406
```

Example output:

```text
========================================
        GitHub Profile Report
========================================
Name           : Meera
Username       : Meera0406
Followers      : 15
Following      : 10
Public Repos   : 8
Location       : Mumbai
Company        : Not Available
Bio            : Software Developer
Created At     : 2026-06-15
Profile URL    : https://github.com/Meera0406
```

## 📖 Concepts Practiced

* REST API Integration
* HTTP GET Requests
* JSON Parsing
* HTTP Status Codes
* Error Handling
* Modular Python Development
* Virtual Environments
* Dependency Management

## 🎯 Learning Outcome

This project helped strengthen my understanding of consuming REST APIs in Python, handling JSON responses, validating API results, and organizing code using a modular project structure.
