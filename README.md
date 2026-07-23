# Multi-Agent Mock Interview System

A simple AI mock interview app where two agents work together to conduct an interview - one picks the questions, the other evaluates the answers.

## How it works

- **Question Agent** - picks the next question from the question bank
- **Evaluator Agent** - sends your answer to Llama3 (via Ollama) and gives a score + feedback
- **Coordinator** - runs the interview by going back and forth between the two agents, and keeps track of scores

## Files

- `main.py` - run this to start
- `question_agent.py` - Question Agent
- `evaluator_agent.py` - Evaluator Agent
- `coordinator.py` - manages the interview flow
- `llm_engine.py` - talks to Ollama/Llama3
- `questions.py` - list of interview questions
- `report_generator.py` - saves the final report to a text file

## Setup

1. Install Ollama and pull the model:
```bash
ollama pull llama3
ollama serve
```

2. Install the only dependency:
```bash
pip install requests
```

3. Run it:
```bash
python main.py
```

## How to use

- Enter your name
- Answer each question when asked
- After each answer, the Evaluator Agent gives you a score out of 10 with feedback
- Type `no` when asked to continue if you want to stop early
- At the end, a report is saved in the `reports/` folder

## Sample questions covered

Python, OOP, Machine Learning, Deep Learning, Transformers, LLMs, RAG, AI Agents
