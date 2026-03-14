from qa_model import generate_answer


class CodeService:

    def ask_question(self, content, question):

        if not content.strip():
            return "No content provided."

        context = content[:2500]

        return generate_answer(question, context)