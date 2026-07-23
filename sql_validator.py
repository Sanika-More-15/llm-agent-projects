import sqlparse
import re

FORBIDDEN_KEYWORDS = [
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER",
    "CREATE", "TRUNCATE", "REPLACE", "ATTACH", "PRAGMA",
]

class ValidationResult:
    def __init__(self, is_valid: bool, message: str = ""):
        self.is_valid = is_valid
        self.message = message


def validate_sql(sql_query: str, known_names: set) -> ValidationResult:
    
    if not sql_query or not sql_query.strip():
        return ValidationResult(False, "Generated SQL is empty.")

    parsed = sqlparse.parse(sql_query)
    if not parsed:
        return ValidationResult(False, "Could not parse the SQL query.")

    statement = parsed[0]
    statement_type = statement.get_type()  # e.g. 'SELECT', 'INSERT', 'UNKNOWN'

    if statement_type != "SELECT":
        return ValidationResult(
            False,
            f"Only SELECT queries are allowed. Detected statement type: {statement_type}",
        )

    upper_sql = sql_query.upper()
    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", upper_sql):
            return ValidationResult(
                False, f"Query contains a forbidden keyword: {keyword}"
            )

    words = re.findall(r"[a-zA-Z_][a-zA-Z0-9_]*", sql_query.lower())
    if known_names and not any(word in known_names for word in words):
        return ValidationResult(
            False,
            "Query does not appear to reference any known table or column.",
        )

    return ValidationResult(True, "Query looks valid.")
