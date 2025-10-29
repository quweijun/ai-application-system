import chromadb
from typing import List, Dict, Any
import hashlib
import uuid

class VectorStore:
    """向量存储管理器"""
    
    def __init__(self, persist_directory: str = "./knowledge_base/vector_db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection("documents")
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """添加文档到向量数据库"""
        ids = []
        texts = []
        metadatas = []
        
        for doc in documents:
            doc_id = str(uuid.uuid4())
            ids.append(doc_id)
            texts.append(doc['content'])
            metadatas.append({
                'source': doc.get('source', 'unknown'),
                'title': doc.get('title', ''),
                'page': doc.get('page', 0)
            })
        
        self.collection.add(
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
    
    def search(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """语义搜索"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        documents = []
        for i in range(len(results['documents'][0])):
            documents.append({
                'content': results['documents'][0][i],
                'metadata': results['metadatas'][0][i],
                'distance': results['distances'][0][i] if results['distances'] else None
            })
        
        return documents

    def delete_collection(self):
        """删除集合"""
        self.client.delete_collection("documents")