# Create a vector store and add the split documents
from langchain_community.vectorstores import Chroma
from src.ragyt.embedding import EmbeddingManager

class VectorStoreManager:
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model

    def create(self, chunks):
        vs=  Chroma.from_documents(
            documents=chunks,
            embedding=self.embedding_model,
            persist_directory="./data/vector_store",
            collection_name="my_collection2"
        )
        print("Vector store created successfully.")
        return vs

    def load(self):
        vectorstore = Chroma(
            collection_name="my_collection2",
            persist_directory="./data/vector_store",
            embedding_function=self.embedding_model,
        )
        print("Vector store loaded successfully.")
        return vectorstore
