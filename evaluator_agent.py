from llm_engine import ask_llm

# Evaluator Agent - only job is judging an answer.
# Doesn't decide which question to ask.

class EvaluatorAgent:
    def evaluate(self, student_name, topic, question, answer):
        print("\n[Evaluator Agent] Sending answer to LLM for evaluation...")

        prompt = f"""
You are an expert technical interviewer.

Evaluate the student's answer.

Student Name: {student_name}
Topic: {topic}
Question: {question}
Student Answer: {answer}

Reply in this format:

Score: <number out of 10>

Evaluation:
Correct, partially correct, or incorrect - and why.

Missing Points:
Important points the answer missed.

Improved Answer:
A better version of the answer.
"""

        evaluation_text = ask_llm(prompt)
        score = self._extract_score(evaluation_text)

        print(f"[Evaluator Agent] Score: {score}/10")
        return evaluation_text, score

    # Pulls the "Score: X/10" number out of the LLM's reply
    def _extract_score(self, evaluation_text):
        try:
            for line in evaluation_text.split("\n"):
                if "score" in line.lower():
                    words = line.replace("/", " ").replace(":", " ").split()
                    for word in words:
                        if word.isdigit() and 0 <= int(word) <= 10:
                            return int(word)
            return 0
        except Exception:
            return 0