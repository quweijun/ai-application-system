from abc import ABC, abstractmethod
from typing import Dict, Any
import json

class BaseTool(ABC):
    """工具基类"""
    
    def __init__(self, name: str, description: str, keywords: List[str] = None):
        self.name = name
        self.description = description
        self.keywords = keywords or []
    
    @abstractmethod
    def execute(self, input_text: str) -> Dict[str, Any]:
        """执行工具"""
        pass
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "name": self.name,
            "description": self.description,
            "keywords": self.keywords
        }