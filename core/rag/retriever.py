from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
import numpy as np
import hashlib

class HybridRetriever:
    """混合检索器：结合语义搜索和关键词搜索"""
    
    def __init__(self, vector_store, model_name: str = "all-MiniLM-L6-v2"):
        self.vector_store = vector_store
        self.embedding_model = SentenceTransformer(model_name)
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """语义搜索"""
        return self.vector_store.search(query, top_k)
    
    def keyword_search(self, query: str, documents: List[Dict], top_k: int = 3) -> List[Dict[str, Any]]:
        """关键词搜索（简化版）"""
        query_terms = set(query.lower().split())
        scored_docs = []
        
        for doc in documents:
            content = doc['content'].lower()
            score = len(query_terms.intersection(set(content.split())))
            scored_docs.append((score, doc))
        
        # 按分数排序并返回前top_k个
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [doc for score, doc in scored_docs[:top_k]]
    
    def hybrid_search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """混合检索"""
        # 语义搜索
        semantic_results = self.semantic_search(query, top_k * 2)
        
        # 关键词搜索
        keyword_results = self.keyword_search(query, semantic_results, top_k)
        
        # 合并和去重
        seen_contents = set()
        final_results = []
        
        for result in semantic_results + keyword_results:
            content_hash = hashlib.md5(result['content'].encode()).hexdigest()
            if content_hash not in seen_contents:
                seen_contents.add(content_hash)
                final_results.append(result)
        
        return final_results[:top_k]