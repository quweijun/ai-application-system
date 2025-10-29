from .base_tool import BaseTool
import re
import math

class CalculatorTool(BaseTool):
    """计算器工具"""
    
    def __init__(self):
        super().__init__(
            name="calculator",
            description="执行数学计算，支持加减乘除、幂运算、三角函数等",
            keywords=["计算", "算", "加", "减", "乘", "除", "平方", "根号", "sin", "cos"]
        )
    
    def execute(self, input_text: str) -> Dict[str, Any]:
        """执行计算"""
        try:
            # 提取数学表达式
            expression = self._extract_expression(input_text)
            
            # 安全评估表达式
            result = self._safe_eval(expression)
            
            return {
                "tool": self.name,
                "input": input_text,
                "expression": expression,
                "result": result,
                "success": True
            }
        except Exception as e:
            return {
                "tool": self.name,
                "input": input_text,
                "error": str(e),
                "success": False
            }
    
    def _extract_expression(self, text: str) -> str:
        """从文本中提取数学表达式"""
        # 简单的关键词匹配
        math_keywords = ["计算", "算", "等于", "是多少"]
        for keyword in math_keywords:
            if keyword in text:
                # 提取关键字后的内容
                parts = text.split(keyword)
                if len(parts) > 1:
                    return parts[1].strip()
        
        # 如果没找到关键词，返回原文本
        return text.strip()
    
    def _safe_eval(self, expression: str) -> float:
        """安全评估数学表达式"""
        # 清理表达式
        expression = expression.replace(' ', '').replace('×', '*').replace('÷', '/')
        
        # 定义安全函数
        safe_dict = {
            'abs': abs, 'round': round, 'min': min, 'max': max,
            'pow': pow, 'sqrt': math.sqrt,
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'log': math.log, 'log10': math.log10,
            'pi': math.pi, 'e': math.e
        }
        
        # 简单的表达式验证
        if not re.match(r'^[0-9+\-*/().\s\w]+$', expression):
            raise ValueError("表达式包含不安全字符")
        
        try:
            # 使用eval执行计算
            result = eval(expression, {"__builtins__": {}}, safe_dict)
            return float(result)
        except Exception as e:
            raise ValueError(f"计算错误: {str(e)}")