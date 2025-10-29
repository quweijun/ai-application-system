"""
AI Agent系统演示
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.agents.multi_agent_system import MultiAgentSystem
from core.tools.tool_manager import ToolManager
from core.tools.calculator import CalculatorTool
from core.tools.web_search import WebSearchTool
from core.tools.file_processor import FileProcessorTool

def setup_agent_system():
    """设置Agent系统"""
    print("🛠️ 初始化Agent系统...")
    
    # 1. 初始化工具管理器
    tool_manager = ToolManager()
    
    # 2. 初始化多Agent系统
    multi_agent_system = MultiAgentSystem()
    
    # 3. 为执行Agent分配工具
    tools = [
        CalculatorTool(),
        WebSearchTool(),
        FileProcessorTool()
    ]
    multi_agent_system.assign_tools_to_executor(tools)
    
    return multi_agent_system, tool_manager

def single_agent_demo():
    """单Agent演示"""
    print("\n🎯 单Agent任务执行演示")
    print("=" * 50)
    
    multi_agent_system, tool_manager = setup_agent_system()
    
    # 测试任务
    test_tasks = [
        "计算 125 的平方根加上 45 除以 3 的结果",
        "搜索关于人工智能的最新发展",
        "创建一个名为test.txt的文件，内容为'Hello, Agent System!'",
        "计算圆的面积，半径为8.5厘米"
    ]
    
    for i, task in enumerate(test_tasks, 1):
        print(f"\n{i}. 任务: {task}")
        print("执行中...")
        
        result = multi_agent_system.execute_complex_task(task)
        
        print(f"   完成状态: {'✅ 成功' if result['success'] else '❌ 失败'}")
        print(f"   完成步骤: {result['completed_steps']}/{result['total_steps']}")
        
        if result['execution_results']:
            last_result = result['execution_results'][-1]['result']
            if last_result.get('success'):
                print(f"   执行结果: {last_result.get('result', 'N/A')}")

def multi_step_reasoning_demo():
    """多步推理演示"""
    print("\n🔍 多步推理任务演示") 
    print("=" * 50)
    
    multi_agent_system, _ = setup_agent_system()
    
    complex_tasks = [
        "研究人工智能对就业市场的影响并撰写分析报告",
        "制定一个学习机器学习的三个月计划",
        "分析气候变化的主要原因和应对措施"
    ]
    
    for task in complex_tasks:
        print(f"\n📋 复杂任务: {task}")
        print("开始多步推理和执行...")
        
        result = multi_agent_system.execute_complex_task(task)
        
        print(f"任务状态: {'✅ 完成' if result['success'] else '❌ 未完成'}")
        print(f"执行步骤: {result['completed_steps']}")
        
        # 显示执行详情
        for exec_result in result['execution_results']:
            step_info = exec_result['step']
            step_desc = exec_result['description']
            tool_result = exec_result['result']
            
            print(f"  步骤 {step_info}: {step_desc}")
            if tool_result.get('success'):
                print(f"    结果: {tool_result.get('result', '执行成功')}")
            else:
                print(f"    错误: {tool_result.get('error', '未知错误')}")

def agent_status_monitoring():
    """Agent状态监控"""
    print("\n📊 Agent系统状态监控")
    print("=" * 50)
    
    multi_agent_system, tool_manager = setup_agent_system()
    
    # 显示Agent状态
    agent_status = multi_agent_system.get_agent_status()
    print("Agent状态:")
    for agent_name, status in agent_status.items():
        print(f"  {agent_name}:")
        print(f"    名称: {status['name']}")
        print(f"    工具数: {status['tools_count']}")
        print(f"    对话历史: {status['conversation_history_length']} 条")
    
    # 显示可用工具
    print("\n可用工具:")
    tools = tool_manager.list_tools()
    for tool in tools:
        print(f"  {tool['name']}: {tool['description']}")
        print(f"    关键词: {', '.join(tool['keywords'])}")

def interactive_agent_demo():
    """交互式Agent演示"""
    print("\n💬 交互式Agent演示")
    print("输入 'status' 查看状态, 'quit' 退出")
    print("-" * 50)
    
    multi_agent_system, _ = setup_agent_system()
    
    while True:
        try:
            user_input = input("\n请输入任务: ").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                print("感谢使用Agent系统！")
                break
            elif user_input.lower() == 'status':
                agent_status = multi_agent_system.get_agent_status()
                print("系统状态:")
                for agent, status in agent_status.items():
                    print(f"  {agent}: {status['name']} (工具: {status['tools_count']})")
                continue
            elif not user_input:
                continue
            
            print("Agent思考中...")
            result = multi_agent_system.execute_complex_task(user_input)
            
            if result['success']:
                print("✅ 任务执行成功！")
                print(f"完成步骤: {result['completed_steps']}/{result['total_steps']}")
                
                # 显示最终结果
                if result['execution_results']:
                    final_result = result['execution_results'][-1]['result']
                    if final_result.get('result'):
                        print(f"执行结果: {final_result['result']}")
            else:
                print("❌ 任务执行失败")
                if result.get('error'):
                    print(f"错误信息: {result['error']}")
        
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            print(f"系统错误: {e}")

if __name__ == "__main__":
    single_agent_demo()
    multi_step_reasoning_demo() 
    agent_status_monitoring()
    interactive_agent_demo()