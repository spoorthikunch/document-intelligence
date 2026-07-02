from app.ingestion import process_all_docs
from app.vector_store import build_vector_store,query_vector
from app.chain import answer
all_chunks1=process_all_docs("data/documents")
build_vector_store(all_chunks=all_chunks1)
queries=["What is RAG?",
    "What is hybrid search?",
    "What are RAGAS metrics?",
    "What is semantic chunking?",
    "What is the difference between faithfulness and answer relevancy?"]

for query in queries:
    result=query_vector(query)
    response=answer(result,query)
    print(f"Q: {query}")
    print(f"A: {response[:200]}")
    print("---")