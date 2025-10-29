from langchain.llms import OpenAI
from langchain.agents import initialize_agent, Tool, AgentType
from langchain.chains import RetrievalQA
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import TextLoader, PyPDFLoader
import os
from typing import List, Dict, Any

class LangChainRAGSystem:
    """基于LangChain的RAG系统"""
    
    def __init__(self, persist_directory: str = "./knowledge_base/vector_db"):
        self.persist_directory = persist_directory
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.vector_store = None
        self.qa_chain = None
    
    def load_documents(self, file_paths: List[str]):
        """加载文档到向量数据库"""
        documents = []
        
        for file_path in file_paths:
            if file_path.endswith('.pdf'):
                loader = PyPDFLoader(file_path)
            else:
                loader = TextLoader(file_path, encoding='utf-8')
            
            loaded_docs = loader.load()
            documents.extend(loaded_docs)
        
        # 文本分割
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(documents)
        
        # 创建向量存储
        self.vector_store = Chroma.from_documents(
            documents=splits,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        
        print(f"成功加载 {len(splits)} 个文档块")
    
    def create_qa_chain(self, llm=None):
        """创建问答链"""
        if not self.vector_store:
            raise ValueError("请先加载文档")
        
        if llm is None:
            # 使用本地模型
            from langchain.llms import LlamaCpp
            llm = LlamaCpp(
                model_path="models/llama-7b.ggmlv3.q4_0.bin",
                temperature=0.7,
                max_tokens=2000,
                top_p=1,
                verbose=True,
            )
        
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=self.vector_store.as_retriever(),
            return_source_documents=True
        )
    
    def query(self, question: str) -> Dict[str, Any]:
        """查询RAG系统"""
        if not self.qa_chain:
            raise ValueError("请先创建QA链")
        
        result = self.qa_chain({"query": question})
        return {
            "answer": result["result"],
            "source_documents": [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in result["source_documents"]
            ]
        }

class LangChainAgent:
    """基于LangChain的Agent系统"""
    
    def __init__(self, tools: List[Tool] = None):
        self.llm = OpenAI(temperature=0) if self._check_openai_key() else None
        self.tools = tools or []
        self.agent = None
        
        if self.llm:
            self.initialize_agent()
    
    def _check_openai_key(self) -> bool:
        """检查OpenAI API密钥"""
        return "OPENAI_API_KEY" in os.environ
    
    def initialize_agent(self):
        """初始化Agent"""
        if not self.llm:
            print("未设置OpenAI API密钥，使用模拟模式")
            return
        
        self.agent = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
    
    def add_tool(self, tool: Tool):
        """添加工具"""
        self.tools.append(tool)
        if self.agent:
            self.initialize_agent()  # 重新初始化
    
    def run(self, input_text: str) -> str:
        """运行Agent"""
        if not self.agent:
            return f"模拟执行: {input_text}"
        
        try:
            return self.agent.run(input_text)
        except Exception as e:
            return f"Agent执行错误: {str(e)}"