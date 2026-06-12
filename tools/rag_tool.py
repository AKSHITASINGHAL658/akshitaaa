import os
import chromadb
from sentence_transformers import SentenceTransformer

def query_knowledge_base(search_query: str, sku: str, region: str) -> str:
    """
    Queries the local ChromaDB vector database for specific contractual agreements,
    SOP guidelines, and regional constraints matching the current operational state.
    """
    # 1. Point directly to your local persistent database cache directory
    db_path = os.path.join(os.getcwd(), "data", "chroma_db")
    client = chromadb.PersistentClient(path=db_path)
    
    # 2. Safely capture the target collection
    try:
        collection = client.get_collection(name="supply_chain_kb")
    except Exception:
        return "Warning: Local supply_chain_kb vector collection not found in ChromaDB."

    # 3. Vectorize your incoming search string query locally for free using sentence-transformers
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
    query_vector = embedding_model.encode(search_query).tolist()

    # 4. Query ChromaDB using the structured compound $and operator syntax
    try:
        results = collection.query(
            query_embeddings=[query_vector],
            n_results=2,  # Extract the top 2 highly matching text documents/clauses
            where={
                "$and": [
                    {"sku": sku},
                    {"region": region}
                ]
            }
        )
        
        # 5. Collate and return the found string segments
        if results and results.get("documents") and len(results["documents"][0]) > 0:
            return "\n\n".join(results["documents"][0])
        else:
            return f"No specific regional SOP overrides or contractual SLA clauses found in the database for {sku} in {region}. Applying standard national logistical defaults."
            
    except Exception as e:
        return f"Metadata lookup notice: Local matching bypassed. Details: {str(e)}"