from typing import List, Dict, Any
from .vector_store import VectorStore
from .retriever import HybridRetriever
from .generator import RAGGenerator

class RAGPipeline:
    """完整的RAG流水线"""
    
    def __init__(self, knowledge_base_path: str = "./knowledge_base/vector_db"):
        self.vector_store = VectorStore(knowledge_base_path)
        self.retriever = HybridRetriever(self.vector_store)
        self.generator = RAGGenerator()
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """添加文档到知识库"""
        self.vector_store.add_documents(documents)
        print(f"成功添加 {len(documents)} 个文档到知识库")
    
    def query(self, question: str, top_k: int = 5) -> Dict[str, Any]:
        """查询RAG系统"""
        # 检索相关文档
        retrieved_docs = self.retriever.hybrid_search(question, top_k)
        
        # 生成回答
        if retrieved_docs:
            result = self.generator.generate_with_sources(question, retrieved_docs)
        else:
            result = {
                "answer": "抱歉，在知识库中没有找到相关信息。",
                "sources": [],
                "retrieved_count": 0
            }
        
        return result
    
    def batch_query(self, questions: List[str], top_k: int = 3) -> List[Dict[str, Any]]:
        """批量查询"""
        results = []
        for question in questions:
            result = self.query(question, top_k)
            results.append({
                "question": question,
                **result
            })
        return results