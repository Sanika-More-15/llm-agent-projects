# Multi-agent mock interview system.
# Question Agent picks questions, Evaluator Agent scores answers,
# Coordinator ties them together.

from questions import questions
from question_agent import QuestionAgent
from evaluator_agent import EvaluatorAgent
from coordinator import InterviewCoordinator
from report_generator import save_report


def main():
    print("Multi-Agent Mock Interview System\n")

    student_name = input("Enter your name: ")
    if student_name.strip() == "":
        student_name = "Student"

    question_agent = QuestionAgent(questions)
    evaluator_agent = EvaluatorAgent()
    coordinator = InterviewCoordinator(student_name, question_agent, evaluator_agent)

    coordinator.run_interview()

    report = coordinator.generate_final_report()
    print(report)

    filename = save_report(student_name, report)
    print("Report saved at:", filename)


if __name__ == "__main__":
    main()