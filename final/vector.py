import chromadb as db
import hashlib

from pdf_utils import read_pdf, text_chunk
from llm_service import embed_text

from typing import Any


def _client():
    client = db.PersistentClient(path="./chroma_db")
    return client


def _collection_name()->str:
    
    return 'DOCUMENT_COLLECTIO_pdf'


def create_collection():
    client = _client()
    collection_name = _collection_name()
    return client.get_or_create_collection(collection_name)

def clear_collection():
    client = _client()
    collection_name = _collection_name()
    try:
        client.delete_collection(collection_name)
    except Exception as ex:
        return create_collection()

def create_vector(file_name: str):
    clear_collection()
    pages = read_pdf(file_name)  
    chuncks = text_chunk(pages)

    documents = []
    embeddings = []
    metadatas = []
    ids = []
  
    for i, chunk in enumerate(chuncks, start=1): 
        # حماية ضد السبلنج المتنوع للمفتاح (chunk / chunck)
        chunk_num = chunk.get("chunk", chunk.get("chunck", i))
        
        # إنشاء معرف فريد ونظيف للـ Chunk
        chunk_id = f"File_{file_name}_Page_{chunk['page']}_Chunk_{chunk_num}-{i}"
        ids.append(chunk_id)

        metadatas.append(
            {
                "source": file_name,
                "page": chunk["page"],
                "chunk": chunk_num,
            }
        )
       
        documents.append(chunk["text"])
        
        # التأكد من إضافة قائمة الأرقام المباشرة [float, float, ...]
        emb = embed_text(chunk["text"])
        embeddings.append(emb)

    collection = create_collection()

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return collection.count()

def retrieve_chunks( 
    question: str,
    top_k: int = 4,
) -> list[dict[str, Any]]:
    if not question.strip():
        return []
    collection = create_collection()

    count = collection.count()

    if count == 0:
        return []

    query_embedding = embed_text(
        question
    )
    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, count),
        include=[
            "documents",
            "metadatas",
            "distances",
        ],
    )

    documents = result.get(
        "documents",
        [[]],
    )[0]

    metadatas = result.get(
        "metadatas",
        [[]],
    )[0]

    distances = result.get(
        "distances",
        [[]],
    )[0]

    retrieved = []

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances,
    ):
        retrieved.append(
            {
                "text": document,
                "source": metadata.get(
                    "source",
                    "Unknown",
                ),
                "page": metadata.get(
                    "page",
                    "?",
                ),
                "chunk": metadata.get(
                    "chunk",
                    "?",
                ),
                "distance": distance,
            }
        )

    return retrieved



if __name__ == "__main__":
    length_saved = create_vector("Ahmed_Barakat_Samra_CV.pdf")
   
    retrieved_chunks = retrieve_chunks("Is Ahmed has very big experience in python?")
    for chunk in retrieved_chunks:
        print("OUTPUT RETRIVE DATA : ",chunk["text"])