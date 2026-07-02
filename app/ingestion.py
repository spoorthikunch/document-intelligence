import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
import fitz

def load_documents(file_path:str)->str:
    doc=fitz.open(file_path)
    text=""
    for page in doc:
        text+=page.get_text()
    return text
def clean_text(text:str)->str:
    text=re.sub(r'\s+',' ',text)
    text=text.strip()
    return text
def chunk_docs(text:str,source:str)->list:
    splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    chunks=splitter.split_text(text)
    return [{'text':chunk,'source':source,'id':i} for i,chunk in enumerate(chunks)]
def process_all_docs(folder_path:str)->list:
    all_chunks=[]
    for file in Path(folder_path).glob("*.pdf"):
        print(f"Processed File {file.name}")
        text=load_documents(str(file))
        text=clean_text(text)
        chunks=chunk_docs(text,file.name)
        all_chunks.extend(chunks)
        print(f"Generated {len(chunks)} chunks from {file.name}")
    
    print(f"Total chunks: {len(all_chunks)}")
    return all_chunks    

