from os import name
from document_services import process_pdf
from rag_service import add_documents_to_collection, retrieve_documents
from llm_service import ask_ai
if __name__ == "__main__":
    
    chuncks = process_pdf("Ahmed_Barakat_Samra_CV.pdf","Ahmed_Barakat_Samra_CV.pdf")
    count_addeda = add_documents_to_collection(chuncks)
    #print(f"Added {count_addeda} chunks to the collection.")
    user_query = "What is the best job title or position for Ahmed Barakat Samra based on his experience?"
    possiple_results = retrieve_documents(user_query,4   )
    context_text = "\n\n---\n\n".join([chunk["text"] for chunk in possiple_results])
    user_prompt = f"""
    Use the following pieces of context to answer the question at the end. 
If you don't know the answer or if it's not mentioned in the context, just say that you don't know, don't try to make up an answer.
    Contex:
    {context_text}
    question:
    {user_query}
    answer:
    """
    messages = [
            {
          "role": "system", "content": ("You are a helpful RAG assistant. Answer the question based  on the provided context.")
        },
        {
            "role": "user", "content": user_prompt
        }
       ]
    ai_answer = ask_ai(messages) 
    print(f"AI Answer: {ai_answer}")

     
