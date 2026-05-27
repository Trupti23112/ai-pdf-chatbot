stored_chunks = {}

def store_chunks(pdf_id, chunks):

    stored_chunks[pdf_id] = chunks


def retrieve_context(pdf_id, question):

    if pdf_id not in stored_chunks:
        return ""

    # simple retrieval
    context = " ".join(stored_chunks[pdf_id][:3])

    return context


def delete_pdf(pdf_id):

    if pdf_id in stored_chunks:
        del stored_chunks[pdf_id]