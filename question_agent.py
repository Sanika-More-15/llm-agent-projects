# Question Agent - only job is picking the next question.
# Doesn't evaluate answers, doesn't talk to the LLM.

class QuestionAgent:
    def __init__(self, question_bank):
        self.question_bank = question_bank
        self.current_index = 0

    def get_next_question(self):
        if self.current_index >= len(self.question_bank):
            return None

        question_item = self.question_bank[self.current_index]
        self.current_index += 1

        print(f"\n[Question Agent] Next topic: {question_item['topic']}")
        return question_item

    def has_more_questions(self):
        return self.current_index < len(self.question_bank)