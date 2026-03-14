from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)


def generate_answer(question, context):

    if not context.strip():
        return "No relevant information found."

    context = context[:2500]

    prompt = f"""
Answer the question using ONLY the document.

Document:
{context}

Question:
{question}

Answer clearly.
"""

    result = generator(
        prompt,
        max_new_tokens=150,
        do_sample=False
    )

    answer = result[0]["generated_text"]

    return answer.replace(prompt, "").strip()