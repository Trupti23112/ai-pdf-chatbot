chat_histories = {}

def chat_with_pdf(pdf_id: str, question: str, context: str):

    try:

        if not context or context.strip() == "":
            answer = "I could not find relevant information in the PDF."

        else:
            answer = f"""
Based on the PDF, here is the relevant information:

{context[:1500]}
"""

        if pdf_id not in chat_histories:
            chat_histories[pdf_id] = []

        chat_histories[pdf_id].append({
            "question": question,
            "answer": answer
        })

        return answer

    except Exception as e:
        return f"Error: {str(e)}"


def clear_history(pdf_id: str):

    if pdf_id in chat_histories:
        del chat_histories[pdf_id]