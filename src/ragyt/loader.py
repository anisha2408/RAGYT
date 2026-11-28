import os
from langchain_community.document_loaders import Docx2txtLoader, JSONLoader, PyPDFLoader, PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
from langchain_core.documents import Document

def load_AllDocs(path : str):
    dir_path = Path(path)
    all_docs = []

    for doc in dir_path.glob('**/*'):
        if doc.suffix.lower() == '.pdf':
            loader = PyPDFLoader(str(doc))
            loaded_docs = loader.load()
            all_docs.extend(loaded_docs)
        elif doc.suffix.lower() == '.txt':
            with open(doc, 'r', encoding='utf-8') as f:
                content = f.read()
                all_docs.append(
                    Document(
                        page_content=content,
                        metadata={
                            "source": str(doc)
                        }
                    )
                )
        elif doc.suffix.lower() == '.docx':
            loader = Docx2txtLoader(str(doc))
            loaded_docs = loader.load()
            all_docs.extend(loaded_docs)
        
        elif doc.suffix.lower() == '.json':
            loader = JSONLoader(str(doc))
            loaded_docs = loader.load()
            all_docs.extend(loaded_docs)


        print(f"Loaded {doc.name} with {len(loaded_docs)} pages.")

    
    print(f"Loaded {len(all_docs)} pages from {path}")
    return all_docs

