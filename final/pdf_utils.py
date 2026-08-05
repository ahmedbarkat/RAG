from pypdf import PdfReader
from typing import TypedDict

class PageData(TypedDict):
    text: str
    page_num: int


def read_pdf(file_path: str)-> list[PageData]: 
    file  = PdfReader(file_path)
    page_data = []
    for page_num, page in enumerate(file.pages, start = 1):
        text = page.extract_text()
        if text and text.split():
          page_data.append({"page":page_num, "text":text})
    return page_data


def text_chunk(page_data: PageData, chunk_size:int=900, chunk_overlap:int=150)-> list[str]:
    """Split the text into chunks of size `chunk`"""
    chunks = []
    start = 0
    if chunk_size == 0:
        raise ValueError("Chunk size cannot be zero")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Invalid chunk overlap: {}, must between 0 and {}".format(chunk_overlap, chunk_size)
        )
    
    # Loop through the text
    for chunck_num, data in enumerate(page_data, start=1): 
        while start < len(data["text"]):
              end = min(start + chunk_size, len(data["text"]))
              chunck = data["text"][start:end]
              chunks.append({"chunck":chunck_num, "text":chunck.split("\n")[0], "page": data["page"]})
              start = end-chunk_overlap 
              if end == len(data["text"]) and start != 0:
                          break
    return chunks



def convert_pages_to_chunks(file_name:str,pages: list[str], chunk_size:int=900, chunk_overlap:int=150)-> list[str]:
    """Convert the pages of a PDF file into chunks"""
    chunks_data = []
    for i, page in enumerate(pages, start = 1):
        chunks = text_chunk(page_data=page, chunk_size=chunk_size,chunk_overlap=chunk_overlap)
        for j, chunck in enumerate(chunks, start=1): 
            chunk_id = f"""File_Name{file_name}-Page{i}-chunk{j}"""
            chunks_data.append({"chunk":chunk_id,"text":chunck["text"], "page":i })
    return chunks_data           