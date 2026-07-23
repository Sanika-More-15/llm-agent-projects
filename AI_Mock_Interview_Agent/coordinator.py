# Coordinator - manages the workflow between the two agents.
# Doesn't ask questions or evaluate answers itself, just delegates.

class InterviewCoordinator:
    def __init__(self, student_name, question_agent, evaluator_agent):
        self.student_name = student_name
        self.question_agent = question_agent
        self.evaluator_agent = evaluator_agent
        self.history = []
        self.total_score = 0

    def run_interview(self):
        print("\nStarting interview...\n")
        question_number = 1

        while self.question_agent.has_more_questions():
            question_item = self.question_agent.get_next_question()
            topic = question_item["topic"]
            question = question_item["question"]

            print(f"\nQuestion {question_number} ({topic}): {question}")
            answer = input("\nYour answer: ")

            if answer.strip() == "":
                answer = "No answer provided."

            evaluation_text, score = self.evaluator_agent.evaluate(
                self.student_name, topic, question, answer
            )

            print("\n" + evaluation_text)

            self.total_score += score
            self.history.append({
                "topic": topic,
                "question": question,
                "answer": answer,
                "evaluation": evaluation_text,
                "score": score,
            })

            question_number += 1

            choice = input("\nContinue? yes/no: ")
            if choice.lower() != "yes":
                break

        print("\nInterview finished.")

    # Builds the final summary from everything collected during the interview
    def generate_final_report(self):
        total_questions = len(self.history)
        average_score = self.total_score / total_questions if total_questions else 0

        report = f"""
Mock Interview Report
======================
Student: {self.student_name}
Questions asked: {total_questions}
Total score: {self.total_score}
Average score: {average_score:.2f}/10

Question-wise breakdown:
"""

        for index, item in enumerate(self.history, start=1):
            report += f"""
{index}. [{item['topic']}] {item['question']}
Answer: {item['answer']}
Score: {item['score']}/10
Evaluation: {item['evaluation']}
"""

        return report