from tools.rag_tool import query_knowledge_base

def procurement_agent(state):
    """
    Calculates deterministic procurement requirements and injects relevant 
    contextual text clauses pulled from ChromaDB into the workflow state.
    """
    # 1. Pull current pipeline variables from your running state context
    forecast = state["forecast"]
    inventory = state["inventory"]
    sku = state["sku"]
    region = state["region"]
    risk = state.get("risk", "LOW")

    # 2. Execute exact base supply chain mathematics
    # Safety stock is defined here as 20% of your current demand forecast run-rate
    safety_stock = forecast * 0.2
    calculated_reorder = max(0, int(forecast + safety_stock - inventory))
    
    # Save the base mathematical baseline into the global state map
    state["reorder_qty"] = calculated_reorder

    # 3. EXECUTE SEMANTIC VECTOR SEARCH (RAG)
    # Assemble a highly specific textual query targeting the corporate document vault
    search_query = f"Standard Operating Procedure, minimum ordering guidelines, batch constraints, transport restrictions, and safety buffers for {sku} in {region}"
    
    # Fetch matching clauses completely locally out of ChromaDB
    retrieved_text = query_knowledge_base(search_query, sku=sku, region=region)
    
    # Pack the text snippet bundle into the shared LangGraph token array for Groq to audit
    state["kb_context"] = retrieved_text

    return state