"""
函数调用演示
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.tools.tool_manager import ToolManager
from frameworks.orchestration import FunctionCallingParser
import json

def function_calling_basic():
    """基础函数调用演示"""
    print("🔧 函数调用演示")
    print("=" * 50)
    
    # 1. 初始化工具管理器和函数解析器
    tool_manager = ToolManager()
    function_parser = FunctionCallingParser()
    
    # 2. 显示可用工具
    print("可用工具:")
    tools = tool_manager.list_tools()
    for i, tool in enumerate(tools, 1):
        print(f"  {i}. {tool['name']}: {tool['description']}")
    
    # 3. 测试函数调用
    test_cases = [
        "计算 45 乘以 78 加上 123 的结果",
        "搜索人工智能的最新研究进展",
        "创建一个名为demo.txt的文件，内容为'函数调用测试'",
        "计算半径为10的圆的面积"
    ]
    
    print("\n🧪 函数调用测试:")
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. 输入: {test_case}")
        
        # 寻找合适的工具
        suitable_tool = tool_manager.find_suitable_tool(test_case)
        if suitable_tool:
            print(f"   选择工具: {suitable_tool.name}")
            
            # 执行工具
            result = suitable_tool.execute(test_case)
            print(f"   执行结果: {result.get('success', False)}")
            
            if result.get('success'):
                print(f"   输出: {result.get('result', 'N/A')}")
            else:
                print(f"   错误: {result.get('error', '未知错误')}")
        else:
            print("   ❌ 未找到合适的工具")

def function_parsing_demo():
    """函数解析演示"""
    print("\n📖 函数解析演示")
    print("=" * 50)
    
    function_parser = FunctionCallingParser()
    
    # 测试函数调用文本解析
    test_function_calls = [
        'calculator(expression="45 + 78 * 2")',
        'web_search(query="人工智能")',
        'file_processor(action="write", filename="test.txt", content="Hello World")',
        'invalid_function(arg1="value")'
    ]
    
    for i, func_call in enumerate(test_function_calls, 1):
        print(f"\n{i}. 函数调用文本: {func_call}")
        
        parsed = function_parser.parse_function_call(func_call)
        if parsed:
            print(f"   解析结果:")
            print(f"     函数: {parsed['function']}")
            print(f"     参数: {json.dumps(parsed['arguments'], ensure_ascii=False)}")
        else:
            print("   ❌ 无法解析函数调用")

def tool_integration_demo():
    """工具集成演示"""
    print("\n🔄 工具集成演示")
    print("=" * 50)
    
    tool_manager = ToolManager()
    
    # 复杂任务执行
    complex_tasks = [
        {
            "name": "数学计算任务",
            "steps": [
                "计算 125 的平方根",
                "将结果乘以 15",
                "再加上 48"
            ]
        },
        {
            "name": "文件操作任务", 
            "steps": [
                "创建计算报告文件",
                "写入计算结果",
                "读取文件验证内容"
            ]
        }
    ]
    
    for task in complex_tasks:
        print(f"\n📋 任务: {task['name']}")
        
        intermediate_results = []
        current_value = None
        
        for step in task['steps']:
            print(f"  执行: {step}")
            
            # 根据步骤内容选择工具
            tool = tool_manager.find_suitable_tool(step)
            if tool:
                # 如果是计算器，可以传递中间结果
                if tool.name == "calculator" and current_value is not None:
                    step = f"{current_value} {step}"
                
                result = tool.execute(step)
                
                if result.get('success'):
                    step_result = result.get('result')
                    print(f"    结果: {step_result}")
                    
                    # 保存中间结果用于后续步骤
                    if isinstance(step_result, (int, float)):
                        current_value = step_result
                    intermediate_results.append(step_result)
                else:
                    print(f"    错误: {result.get('error')}")
            else:
                print("    ❌ 无合适工具")
        
        print(f"  最终结果: {intermediate_results[-1] if intermediate_results else '无结果'}")

def advanced_function_calling():
    """高级函数调用功能"""
    print("\n🎯 高级函数调用功能")
    print("=" * 50)
    
    tool_manager = ToolManager()
    function_parser = FunctionCallingParser()
    
    # 模拟LLM生成的函数调用
    llm_responses = [
        "我需要计算一些数学问题。calculator(expression=\"(15 + 27) * 3 / 4\")",
        "请搜索最新消息。web_search(query=\"AI新闻\")",
        "保存这个结果。file_processor(action=\"write\", filename=\"result.txt\", content=\"最终答案: 42\")"
    ]
    
    for i, response in enumerate(llm_responses, 1):
        print(f"\n{i}. LLM响应: {response}")
        
        # 解析函数调用
        func_call = function_parser.parse_function_call(response)
        if func_call:
            function_name = func_call['function']
            arguments = func_call['arguments']
            
            print(f"   检测到函数调用: {function_name}")
            print(f"   参数: {arguments}")
            
            # 执行对应的工具
            tool = tool_manager.get_tool(function_name)
            if tool:
                # 将参数转换为工具输入
                if function_name == "calculator":
                    input_text = arguments.get('expression', '')
                elif function_name == "web_search":
                    input_text = arguments.get('query', '')
                elif function_name == "file_processor":
                    input_text = f"写入文件 {arguments.get('filename', '')} 内容: {arguments.get('content', '')}"
                else:
                    input_text = str(arguments)
                
                result = tool.execute(input_text)
                print(f"   执行结果: {result.get('success', False)}")
                if result.get('result'):
                    print(f"   输出: {result['result']}")
            else:
                print(f"   ❌ 未知工具: {function_name}")
        else:
            print("   未检测到函数调用")

if __name__ == "__main__":
    function_calling_basic()
    function_parsing_demo()
    tool_integration_demo()
    advanced_function_calling()