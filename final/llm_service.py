from dotenv import load_dotenv
import os
from openai import OpenAI
import requests
import ollama

load_dotenv()



def ask_ai(messages:list[dict])-> str:
    model = os.getenv("LLM_PROVIDER")

    if model == "Ollama":
        return ask_ai_ollama(messages)
    else:
        return "Unsupported model. Please check your configuration."
     


def ask_ai_ollama(messages:list[dict])-> str:
    """
    Gets a response from the AI model based on the provided messages.

    Args:
        messages (str): The conversation history.

    Returns:
        str: The response from the AI model.
    """
    payload = {
        "model": os.getenv("LLM_MODAL"),
        "messages": messages,
        "stream": False
    }
    ollama_url = os.getenv("OLLAMA_URL")
    # print(f"messages: {messages}")
    response = requests.post(ollama_url, json=payload)
    
    #print(f"Response from Ollama: {response.status_code}, {vars(response)}")
    response.raise_for_status() 
    data = response.json()
    return data["message"].get("content", "No response received.")
    


def ask_openai(messages:str)-> str:
    """
    Gets a response from the OpenAI model based on the provided messages.

    Args:
        messages (str): The conversation history.   
    """
    client = OpenAI()
    model = os.getenv("OPENAI_MODEL","gpt-4")

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )
    return response.output_text


import os
import ollama

def embed_text(text: str) -> list[float]:
    """Embeds the provided text using Ollama's embedding API."""
    EMBEDDING_MODEL = os.getenv("EMBEDEDD_MODEL", "nomic-embed-text:latest")
 
    try:
        response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=text,
        )
        
        # استخراج قائمة التضمينات
        embeddings = response.embeddings if hasattr(response, "embeddings") else response["embeddings"]
        
        # إذا كان المخرج يحتوي على مصفوفة داخل مصفوفة [[...]]، نأخذ العنصر الأول
        if embeddings and isinstance(embeddings[0], list):
            return embeddings[0]
            
        return embeddings

    except Exception as e:
        raise RuntimeError(
            f"Error while embedding text: review Ollama is installed and "
            f"running model '{EMBEDDING_MODEL}'. Original Error: {e}"
        )