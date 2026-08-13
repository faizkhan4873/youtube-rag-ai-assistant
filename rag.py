from llm import generate_answer


def build_prompt(
    question,
    retrieved_results
):

    context = "\n\n".join(
        [
            result["text"]
            for result in retrieved_results
        ]
    )

    prompt = f"""
You are an AI assistant that answers questions
about a YouTube video.

Use ONLY the information provided in the
video context below.

If the answer cannot be found in the context,
say that the information is not available
in the video.

Video Context:
----------------
{context}
----------------

Question:
{question}

Answer:
"""

    return prompt


def answer_question(
    question,
    retrieved_results
):

    prompt = build_prompt(
        question,
        retrieved_results
    )

    return generate_answer(prompt)