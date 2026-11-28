from dotenv import load_dotenv

from ragyt.loader import load_AllDocs
from ragyt.embedding import (
    EmbeddingManager,
    ChunkingManager,
)
from ragyt.vectorStore import (
    VectorStoreManager,
)


load_dotenv()

#### THIS FILE IS USED TO CREATE A VECTOR STORE ####

print("Loading Documents...")

documents = load_AllDocs(
    "TestData"
)

print(f"Pages loaded: {len(documents)}")

chunk_manager = ChunkingManager()

chunks = chunk_manager.chunk_documents(
    documents
)

print(f"Chunks created: {len(chunks)}")

embedding_manager = EmbeddingManager()

vectorstore = VectorStoreManager(
    embedding_manager.embedding_model
)

vectorstore.create(chunks)

print("Vector store created successfully!")