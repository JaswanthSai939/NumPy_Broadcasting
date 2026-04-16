## Project Overview

This repository is created to practice **NumPy concepts**, specifically **broadcasting rules**, along with setting up a clean and professional Python project environment.

### Project Folder Creation

* Created a folder named **NumPy** to organize all project files.

### Virtual Environment Setup

* Created a virtual environment inside the NumPy folder:

```bash
python -m venv venv
```

---

### Activate Virtual Environment

* Activated the virtual environment using:

```bash
venv\Scripts\activate
```

### Install NumPy

* Installed the NumPy library inside the virtual environment:

```bash
pip install numpy
```

### Generate requirements.txt

* Stored all installed dependencies in a file:

```bash
pip freeze > requirements.txt
```

* This file helps recreate the same environment in other systems.

---

### Environment Variables (.env)

* Created a `.env` file to securely store:

  * API keys
  * Passwords
  * Secret credentials

* This improves security by keeping sensitive data separate from the codebase.

---

### .gitignore File

* Created a `.gitignore` file in the root (NumPy folder) to exclude unnecessary and sensitive files from Git tracking.

### NumPy Practice File

* Created a Python file:

`numpy_broadcasting.py`

* Used for practicing:

  * NumPy broadcasting rules
  * Array operations
  * Shape compatibility

---

## Project Structure

```
NumPy/
│── venv/
│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   ├── .gitignore
│   └── pyvenv.cfg
│
│── .env
│── .gitignore
│── numpy_broadcasting.py
│── README.md
│── requirements.txt
```

---

## 🚀 How to Run

1. Activate the virtual environment:

```bash
venv\Scripts\activate
```

2. Run the Python file:

```bash
python numpy_broadcasting.py
```
