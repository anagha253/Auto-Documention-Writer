import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pydantic import BaseModel

class Manifest(BaseModel):
    file_name: str
    chunks_len: int


def readpdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def process_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = splitter.split_text(text)
    return chunks

def create_manifest(file_path):
    text = readpdf(file_path)
    chunks = process_text(text)
    manifest = Manifest(
        file_name=os.path.basename(file_path),
        chunks_len=len(chunks)
    )
    return manifest

def save_manifest(manifest, output_path):
    with open(output_path, 'w') as f:
        f.write(manifest.json())

if __name__ == "__main__":
    input_pdf = "sample.pdf"  # Replace with your PDF file path
    output_manifest = "manifest.json"
    
    manifest = create_manifest(input_pdf)
    save_manifest(manifest, output_manifest)
    