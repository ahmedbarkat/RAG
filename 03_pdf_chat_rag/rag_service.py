import chromadb


CHROMADB_PATH = "chromadb"
COLLECTION_NAME = "pdf_collection"
client= chromadb.PersistentClient(path=CHROMADB_PATH)

def get_or_create_collection( ):
   
    try:
        collection = client.get_collection(name=COLLECTION_NAME)
    except Exception:
        collection = client.create_collection(name=COLLECTION_NAME)
    return collection



def clean_collection():
    try:
        client.delete_collection(name=COLLECTION_NAME)
    except Exception:
        get_or_create_collection()


def add_documents_to_collection(chunks):
    clean_collection()
    collection = get_or_create_collection()
    ids = []
    documents = []
    metadatas = []  
    for chunk in chunks:
        ids.append(chunk['id'])
        documents.append(chunk['text'])
        metadatas.append(chunk['metadata'])
        
     
    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )
    return len(ids)



def retrieve_documents(query, n_results=4):
    collection = get_or_create_collection()
    results = collection.query(
        query_texts=[query],
        n_results=n_results,
        
    )
    retrieved_chunks = []
    for i in range(len(results['ids'][0])):
        chunk_id = results['ids'][0][i]
        chunk_text = results['documents'][0][i]
        chunk_metadata = results['metadatas'][0][i]
        retrieved_chunks.append({
            'id': chunk_id,
            'text': chunk_text,
            'metadata': chunk_metadata
        })
    return retrieved_chunks