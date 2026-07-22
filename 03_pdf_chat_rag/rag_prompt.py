

def rage_prompt(question: str, suggested_chunks: list) -> str:
    context_section = []
    for i, chunk in enumerate(suggested_chunks, start=1):
        metadata = chunk['metadata']
        source_info = (f"Source: {i}, "
                       f"{metadata.get('file_name', 'Unknown')}, "
       " Page  {metadata['page_number']}, "
        " Chunk  {metadata['chunk_number']}")
        context_section.append(f"""
        {source_info}

        {chunk['text']}
        """)
        
    context = "\n\n".join(context_section)
    return f"""{context}"""   
