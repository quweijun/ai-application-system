"""
模型配置
"""

# 模型配置
MODEL_CONFIGS = {
    "qwen_1.5b": {
        "name": "Qwen/Qwen2-1.5B-Instruct", #Qwen/Qwen2-7B-Instruct改为1.5B
        "type": "causal_lm",
        "context_length": 8192,
        "dtype": "float16"
    },
    "qwen_7b": {
        "name": "Qwen/Qwen2-7不B-Instruct", #Qwen/Qwen2-7B-Instruct改为1.5B
        "type": "causal_lm",
        "context_length": 8192,
        "dtype": "float16"
    },
    "llama_7b": {
        "name": "models/llama-7b.ggmlv3.q4_0.bin", 
        "type": "ggml",
        "context_length": 4096
    },
    "openai_gpt35": {
        "name": "gpt-3.5-turbo",
        "type": "openai",
        "context_length": 4096
    }
}

# 嵌入模型配置
EMBEDDING_CONFIG = {
    "model_name": "sentence-transformers/all-MiniLM-L6-v2",
    "model_kwargs": {"device": "cpu"},
    "encode_kwargs": {"normalize_embeddings": False}
}

# RAG配置
RAG_CONFIG = {
    "chunk_size": 1000,
    "chunk_overlap": 200,
    "similarity_top_k": 5,
    "vector_store": "chroma",
    "search_type": "hybrid"
}

def get_model_config(model_key: str = "qwen_1.5b"): #7b模型改为1.5b
    """获取模型配置"""
    return MODEL_CONFIGS.get(model_key, MODEL_CONFIGS["qwen_1.5b"])

def get_embedding_config():
    """获取嵌入配置"""
    return EMBEDDING_CONFIG

def get_rag_config():
    """获取RAG配置"""
    return RAG_CONFIG