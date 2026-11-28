from dotenv import load_dotenv

from ragyt.embedding import EmbeddingManager
from ragyt.vectorStore import VectorStoreManager
from ragyt.search import SearchManager


load_dotenv()

#### THIS FILE IS USED TO SEARCH THE VECTOR STORE ####

embedding_manager = EmbeddingManager()

vectorstore = VectorStoreManager(
    embedding_manager.embedding_model
).load()

search = SearchManager(vectorstore)

while True:

    query = input("\nAsk a question: ")

    if query.lower() == "exit":
        break

    results = search.search(query)

    for idx, doc in enumerate(results, start=1):

        print("\n")
        print("=" * 80)
        print(f"Result {idx}")
        print("=" * 80)

        print(doc.page_content[:1000])

        print("\nMetadata:")
        print(doc.metadata)