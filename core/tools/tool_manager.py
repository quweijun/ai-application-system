from typing import Dict, Any, List
from .base_tool import BaseTool
from .calculator import CalculatorTool
from .web_search import WebSearchTool
from .file_processor import FileProcessorTool

class ToolManager:
    """工具管理器"""
    
    def __init__(self):
        self.tools = {}
        self.register_default_tools()
    
    def register_default_tools(self):
        """注册默认工具"""
        self.register_tool(CalculatorTool())
        self.register_tool(WebSearchTool())
        self.register_tool(FileProcessorTool())
    
    def register_tool(self, tool: BaseTool):
        """注册工具"""
        self.tools[tool.name] = tool
        print(f"注册工具: {tool.name} - {tool.description}")
    
    def get_tool(self, tool_name: str) -> BaseTool:
        """获取工具"""
        return self.tools.get(tool_name)
    
    def list_tools(self) -> List[Dict[str, Any]]:
        """列出所有工具"""
        return [tool.to_dict() for tool in self.tools.values()]
    
    def execute_tool(self, tool_name: str, input_text: str) -> Dict[str, Any]:
        """执行工具"""
        tool = self.get_tool(tool_name)
        if tool:
            return tool.execute(input_text)
        else:
            return {
                "error": f"工具 '{tool_name}' 不存在",
                "success": False
            }
    
    def find_suitable_tool(self, task: str) -> BaseTool:
        """根据任务寻找合适的工具"""
        for tool in self.tools.values():
            if any(keyword in task.lower() for keyword in tool.keywords):
                return tool
        return None
    
    def get_tools_by_keywords(self, keywords: List[str]) -> List[BaseTool]:
        """根据关键词查找工具"""
        matching_tools = []
        for tool in self.tools.values():
            if any(keyword in tool.keywords for keyword in keywords):
                matching_tools.append(tool)
        return matching_tools