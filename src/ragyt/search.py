from src.ragyt.llm import LLMManager

class SearchManager:

    def __init__(self, vectorstore):
        self.retriever = vectorstore.as_retriever(
            search_kwargs={"k": 5}
        )
        self.llm = LLMManager().llm

    def search(self, query):

        docs = self.retriever.invoke(query)

        return docs


    def ask(self, query):
    
            docs = self.retriever.invoke(query)
            context = "\n\n".join(
                doc.page_content for doc in docs
            )
    
            prompt = f"""
                    You are a helpful AI assistant.
    
                    Answer the question using ONLY the provided context.
                    If the answer is not contained within the context, respond with
                    "There is nothing mentioned in the provided context." and provide an answer based on your own knowledge.
                    User should know that the answer is not based on the provided context.
    
                    Context:
                    {context}
    
                    Question:
                    {query}
                    """
    
            response = self.llm.invoke(prompt)
    
            return response.content
    