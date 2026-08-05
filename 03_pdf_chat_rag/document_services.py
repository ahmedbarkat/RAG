from pypdf import PdfReader
import re


def clean_text(text: str) -> str:
    """إزالة أي رموز Unicode غريبة ناتجة عن قراءة الـ PDF"""
    if not isinstance(text, str):
        return str(text)
    return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\xff\uf000-\uf8ff]', '', text)


def read_pdf(file_path):
    reader = PdfReader(file_path) 
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text().strip()
        pages.append({'page_number': i, 'text': clean_text(page_text).strip()}) 
    return pages



def chunck_text(text, chunk_size=1000, overlap=500):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())
        start = end - overlap  # Move the start point forward by chunk_size - overlap
    return chunks


def process_pdf(file_path,file_name):
    pages = read_pdf(file_path)
    all_chunks = []
    for page_num, page in enumerate(pages, start=1): 
        text = page['text']
        chunks = chunck_text(text)
        for i, chunk in enumerate(chunks, start=1):
            
            all_chunks.append({
                'id': f"{file_path}_page{page_num}_chunk{i}",
                'text': chunk,
                'metadata': {
                    'file_name':file_name,
                    'page_number': page_num,
                    'chunk_number': i
                }
            })
    
    return all_chunks