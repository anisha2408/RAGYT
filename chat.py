from dotenv import load_dotenv

from src.ragyt.embedding import EmbeddingManager
from src.ragyt.vectorStore import VectorStoreManager
from src.ragyt.search import SearchManager


load_dotenv()

#### THIS FILE IS USED TO ANSWER QUESTIONS USING LLM + VECTOR STORE ####

embedding_manager = EmbeddingManager()

vectorstore = VectorStoreManager(
    embedding_manager.embedding_model
).load()

search = SearchManager(vectorstore)

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    answer = search.ask(question)

    print("\nAnswer:")
    print(answer)