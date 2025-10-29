from llama_index import VectorStoreIndex, SimpleDirectoryReader, ServiceContext
from llama_index.llms import OpenAI
from llama_index.tools import QueryEngineTool, ToolMetadata
from llama_index.agent import ReActAgent
import os
from typing import List, Dict, Any

class LlamaIndexRAGSystem:
    """基于LlamaIndex的RAG系统"""
    
    def __init__(self, data_directory: str = "./knowledge_base/documents"):
        self.data_directory = data_directory
        self.index = None
        self.query_engine = None
        self.service_context = None
        
        self._setup_service_context()
    
    def _setup_service_context(self):
        """设置服务上下文"""
        # 使用本地模型或OpenAI
        if "OPENAI_API_KEY" in os.environ:
            llm = OpenAI(model="gpt-3.5-turbo")
        else:
            # 使用本地模型
            from llama_index.llms import LlamaCPP
            llm = LlamaCPP(
                model_path="models/llama-7b.ggmlv3.q4_0.bin",
                temperature=0.1,
                max_new_tokens=2000,
                context_window=3900,
                generate_kwargs={},
                model_kwargs={"n_gpu_layers": 1},
                verbose=True,
            )
        
        self.service_context = ServiceContext.from_defaults(llm=llm)
    
    def load_documents(self):
        """加载文档并创建索引"""
        if not os.path.exists(self.data_directory):
            os.makedirs(self.data_directory)
            print(f"创建数据目录: {self.data_directory}")
            return
        
        try:
            documents = SimpleDirectoryReader(self.data_directory).load_data()
            self.index = VectorStoreIndex.from_documents(
                documents, 
                service_context=self.service_context
            )
            self.query_engine = self.index.as_query_engine()
            print(f"成功加载 {len(documents)} 个文档")
        except Exception as e:
            print(f"文档加载失败: {e}")
    
    def query(self, question: str) -> Dict[str, Any]:
        """查询文档"""
        if not self.query_engine:
            return {"answer": "请先加载文档", "sources": []}
        
        try:
            response = self.query_engine.query(question)
            return {
                "answer": str(response),
                "sources": [
                    {
                        "content": node.node.text,
                        "metadata": node.node.metadata
                    }
                    for node in response.source_nodes
                ] if hasattr(response, 'source_nodes') else []
            }
        except Exception as e:
            return {"answer": f"查询错误: {str(e)}", "sources": []}

class LlamaIndexAgentSystem:
    """基于LlamaIndex的Agent系统"""
    
    def __init__(self, tools: List = None):
        self.tools = tools or []
        self.agent = None
        self._setup_agent()
    
    def _setup_agent(self):
        """设置Agent"""
        if "OPENAI_API_KEY" in os.environ:
            llm = OpenAI(model="gpt-3.5-turbo")
        else:
            from llama_index.llms import LlamaCPP
            llm = LlamaCPP(
                model_path="models/llama-7b.ggmlv3.q4_0.bin",
                temperature=0.1,
                max_new_tokens=2000,
                verbose=True,
            )
        
        if self.tools:
            self.agent = ReActAgent.from_tools(
                self.tools, 
                llm=llm, 
                verbose=True
            )
    
    def add_tool(self, tool):
        """添加工具"""
        self.tools.append(tool)
        self._setup_agent()  # 重新设置
    
    def chat(self, message: str) -> str:
        """与Agent对话"""
        if not self.agent:
            return "Agent未初始化，请先添加工具"
        
        try:
            response = self.agent.chat(message)
            return str(response)
        except Exception as e:
            return f"Agent对话错误: {str(e)}"