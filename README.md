# CodeBridge

**CodeBridge** is a component-based prototype for bidirectional code translation between **C#** and **Python**.

The project demonstrates how a software tool can be organized into reusable and replaceable components:

- User Interface
- Input Handler
- Parser / Rule Detector
- Translator Components
  - C# to Python
  - Python to C#
- Validator / Report Generator
- Output Viewer

## Features

- Translate basic C# code to Python.
- Translate basic Python code to C#.
- Support simple variables, conditions, loops, functions, classes, comments, and console input/output.
- Show a translation report with converted components and warnings.
- Provide a clean web interface for demonstration and academic presentation.

## Project Structure

```text
CodeBridge/
├── app.py
├── components/
│   ├── csharp_to_python.py
│   ├── python_to_csharp.py
│   ├── validator.py
│   └── __init__.py
├── static/
│   ├── style.css
│   └── script.js
├── templates/
│   └── index.html
├── requirements.txt
└── .gitignore
```

## How to Run Locally

```bash
python -m venv .venv
```

### Windows PowerShell

```bash
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### macOS / Linux

```bash
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Important Note

This is a research/course prototype, not a production-ready compiler.  
It focuses on showing the idea of component-based design and simple rule-based code translation.

## Suggested Repository Name

```text
codebridge-component-based-code-translator
```

## Author

Mashhoor Maan Al-Awasheh
