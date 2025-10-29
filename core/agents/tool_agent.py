from .base_agent import BaseAgent
from typing import Dict, Any, List
import json

class ToolAgent(BaseAgent):
    """工具调用Agent - 负责执行具体工具操作"""
    
    def __init__(self, name: str = "Executor", model=None, tools: List = None):
        super().__init__(name, model, tools)
    
    def think(self, input_text: str) -> str:
        """思考选择合适的工具"""
        
        available_tools = [tool.name for tool in self.tools]
        
        thinking_prompt = f"""
        可用的工具: {', '.join(available_tools)}
        任务: {input_text}
        
        请分析任务并选择合适的工具。
        """
        
        # 简化实现 - 实际应该用模型判断
        for tool in self.tools:
            if any(keyword in input_text.lower() for keyword in tool.keywords):
                return f"选择工具: {tool.name}"
        
        return "没有找到合适的工具"
    
    def act(self, input_text: str) -> Dict[str, Any]:
        """执行工具调用"""
        tool_thought = self.think(input_text)
        
        # 提取工具名称
        if "选择工具:" in tool_thought:
            tool_name = tool_thought.replace("选择工具:", "").strip()
            tool = self.get_tool(tool_name)
            
            if tool:
                try:
                    result = tool.execute(input_text)
                    return {
                        "action": "tool_executed",
                        "tool": tool_name,
                        "result": result,
                        "success": True
                    }
                except Exception as e:
                    return {
                        "action": "tool_execution_failed",
                        "tool": tool_name,
                        "error": str(e),
                        "success": False
                    }
        
        return {
            "action": "no_suitable_tool",
            "thought": tool_thought,
            "success": False
        }