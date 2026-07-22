from os import name
from document_services import process_pdf
from rag_service import add_documents_to_collection, retrieve_documents
from llm_service import ask_ai
if __name__ == "__main__":
    
    chuncks = process_pdf("Ahmed_Barakat_Samra_CV.pdf","Ahmed_Barakat_Samra_CV.pdf")
    count_addeda = add_documents_to_collection(chuncks)
    #print(f"Added {count_addeda} chunks to the collection.")
    possiple_results = retrieve_documents("what is the best job title or position for Ahmed Barakat Samra",4   )
    context_text = "\n\n".join([chunk["text"] for chunk in possiple_results])
    messages = [
        {
          "role": "system", "content": ("You are a helpful RAG assistant. Answer the question based  on the provided context.")
        },
        {
            "role": "user", "content": context_text
        }
       ]
    ai_answer = ask_ai(messages) 
    print(f"AI Answer: {ai_answer}")
