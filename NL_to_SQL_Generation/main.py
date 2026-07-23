from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os

import database
import llm_service
import sql_validator

app = FastAPI(title="SQL Generation Assistant", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


class SQLRequest(BaseModel):
    sql: str


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "sql-generation-assistant"}


@app.get("/schema")
def get_schema():
    try:
        schema_text = database.get_schema_text()
        return {"schema": schema_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read schema: {str(e)}")


@app.post("/generate-sql")
def generate_sql(request: QuestionRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        schema_text = database.get_schema_text()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read schema: {str(e)}")

    try:
        sql_query = llm_service.generate_sql(question, schema_text)
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to reach LLM (is Ollama running?): {str(e)}",
        )

    known_names = database.get_table_and_column_names()
    validation = sql_validator.validate_sql(sql_query, known_names)

    explanation = ""

    if validation.is_valid:
        try:
            explanation = llm_service.explain_sql(sql_query)
        except Exception:
            explanation = "(Explanation unavailable - LLM call failed.)"

    return {
        "question": question,
        "sql": sql_query,
        "is_valid": validation.is_valid,
        "validation_message": validation.message,
        "explanation": explanation,
    }


@app.post("/execute-sql")
def execute_sql(request: SQLRequest):
    sql_query = request.sql.strip()

    known_names = database.get_table_and_column_names()
    validation = sql_validator.validate_sql(sql_query, known_names)

    if not validation.is_valid:
        raise HTTPException(status_code=400, detail=validation.message)

    try:
        columns, rows = database.run_select_query(sql_query)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Query execution failed: {str(e)}")

    return {
        "columns": columns,
        "rows": rows,
        "row_count": len(rows),
    }


frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")

if os.path.isdir(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)