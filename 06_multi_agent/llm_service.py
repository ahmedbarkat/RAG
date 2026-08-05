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



def embed_text(text:str)-> list[float]:
    """Embeds the provided text using olama's embedding API."""
    EMBEDDING_MODEL = os.getenv("EMBEDEDD_MODEL","nomic-embed-text:latest")
    
    try:
        response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=text,
        )
       
        if hasattr(response,"embeddings"):
           return response.embeddings
        return response["embeddings"] 
    except Exception as e:
        raise RuntimeError(" Error while embedding text:" \
        "                review Ollama is install and running model {model}" \
        " Original Error {e}") 


    