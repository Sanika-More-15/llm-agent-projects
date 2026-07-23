const API_URL = "http://localhost:8000";

const schemaText = document.getElementById("schema-text");
const questionInput = document.getElementById("question-input");
const generateBtn = document.getElementById("generate-btn");
const loadingDiv = document.getElementById("loading");
const resultSection = document.getElementById("result-section");
const sqlOutput = document.getElementById("sql-output");
const validationMessage = document.getElementById("validation-message");
const explanationOutput = document.getElementById("explanation-output");
const runBtn = document.getElementById("run-btn");
const resultsTableWrapper = document.getElementById("results-table-wrapper");

let currentSQL = "";

async function loadSchema() {
  try {
    const res = await fetch(`${API_URL}/schema`);
    const data = await res.json();
    schemaText.textContent = data.schema;
  } catch (err) {
    schemaText.textContent = "Could not load schema. Is the backend running?";
  }
}

async function generateSQL() {
  const question = questionInput.value.trim();
  if (!question) return;

  resultSection.classList.add("hidden");
  runBtn.classList.add("hidden");
  resultsTableWrapper.innerHTML = "";
  loadingDiv.classList.remove("hidden");
  generateBtn.disabled = true;

  try {
    const res = await fetch(`${API_URL}/generate-sql`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });

    const data = await res.json();

    if (!res.ok) {
      alert(data.detail || "Something went wrong.");
      return;
    }

    currentSQL = data.sql;
    sqlOutput.textContent = data.sql;
    explanationOutput.textContent = data.explanation || "(No explanation available)";

    if (data.is_valid) {
      validationMessage.textContent = "✔ " + data.validation_message;
      validationMessage.className = "valid";
      runBtn.classList.remove("hidden");
    } else {
      validationMessage.textContent = "✘ " + data.validation_message;
      validationMessage.className = "invalid";
      runBtn.classList.add("hidden");
    }

    resultSection.classList.remove("hidden");
  } catch (err) {
    alert("Failed to contact the backend. Is it running on " + API_URL + "?");
  } finally {
    loadingDiv.classList.add("hidden");
    generateBtn.disabled = false;
  }
}

async function runSQL() {
  runBtn.disabled = true;
  resultsTableWrapper.innerHTML = "Running query...";

  try {
    const res = await fetch(`${API_URL}/execute-sql`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ sql: currentSQL }),
    });

    const data = await res.json();

    if (!res.ok) {
      resultsTableWrapper.innerHTML = `<p class="invalid">${data.detail}</p>`;
      return;
    }

    renderTable(data.columns, data.rows);
  } catch (err) {
    resultsTableWrapper.innerHTML = `<p class="invalid">Failed to run query.</p>`;
  } finally {
    runBtn.disabled = false;
  }
}

function renderTable(columns, rows) {
  if (rows.length === 0) {
    resultsTableWrapper.innerHTML = "<p>No results found.</p>";
    return;
  }

  let html = "<table><thead><tr>";
  columns.forEach((col) => (html += `<th>${col}</th>`));
  html += "</tr></thead><tbody>";

  rows.forEach((row) => {
    html += "<tr>";
    row.forEach((cell) => (html += `<td>${cell === null ? "" : cell}</td>`));
    html += "</tr>";
  });

  html += "</tbody></table>";
  resultsTableWrapper.innerHTML = html;
}

generateBtn.addEventListener("click", generateSQL);
runBtn.addEventListener("click", runSQL);
questionInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") generateSQL();
});

loadSchema();
