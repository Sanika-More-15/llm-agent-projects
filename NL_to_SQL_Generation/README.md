# SQL Generation Assistant

A simple AI-powered application that converts natural language questions into SQL queries using Llama 3 (Ollama). Users can generate SQL, validate it, execute it on a SQLite database, and view the results.

## Features

- Convert English questions into SQL
- Generate SQL using Llama 3 (Ollama)
- Execute SELECT queries on SQLite
- Display query results in a table
- Explain generated SQL in simple English

## Technologies Used

- Python
- FastAPI
- SQLite
- Ollama (Llama 3)
- HTML
- CSS
- JavaScript

## Project Structure

```
sql-generation-assistant/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── llm_service.py
│   ├── sql_validator.py
│   ├── shop.db
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

## Installation

1. Clone the repository.

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Start Ollama.

```bash
ollama serve 
  or
ollama pull llama3
ollama run llama3
```

4. Run the application.

```bash
uvicorn main:app --reload
```

5. Open your browser.

```
http://localhost:8000
```

## Sample Questions

- Show all employees.
- List employees with their salaries.
- Show employees in the Engineering department.
- Display all projects.
- Show departments in the company.

## Future Improvements

- Support multiple databases
- Improve SQL validation
- Add query history
- Better user interface