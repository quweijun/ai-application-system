from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import json

class BaseAgent(ABC):
    """AI Agent基类"""
    
    def __init__(self, name: str, model=None, tools: List = None):
        self.name = name
        self.model = model
        self.tools = tools or []
        self.conversation_history = []
    
    @abstractmethod
    def think(self, input_text: str) -> str:
        """思考过程"""
        pass
    
    @abstractmethod
    def act(self, input_text: str) -> Dict[str, Any]:
        """执行动作"""
        pass
    
    def add_tool(self, tool):
        """添加工具"""
        self.tools.append(tool)
    
    def get_tool(self, tool_name: str):
        """获取工具"""
        for tool in self.tools:
            if tool.name == tool_name:
                return tool
        return None
    
    def update_conversation_history(self, role: str, content: str):
        """更新对话历史"""
        self.conversation_history.append({
            "role": role,
            "content": content
        })
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []