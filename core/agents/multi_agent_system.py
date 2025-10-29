from typing import Dict, Any, List
from .planning_agent import PlanningAgent
from .tool_agent import ToolAgent
import json

class MultiAgentSystem:
    """多Agent系统 - 协调多个Agent完成任务"""
    
    def __init__(self):
        self.agents = {}
        self.initialize_agents()
    
    def initialize_agents(self):
        """初始化各个Agent"""
        # 规划Agent
        self.agents["planner"] = PlanningAgent("Planner")
        
        # 执行Agent
        self.agents["executor"] = ToolAgent("Executor")
        
        # 可以添加更多Agent...
    
    def assign_tools_to_executor(self, tools: List):
        """为执行Agent分配工具"""
        for tool in tools:
            self.agents["executor"].add_tool(tool)
    
    def execute_complex_task(self, task: str) -> Dict[str, Any]:
        """执行复杂任务"""
        print(f"开始执行任务: {task}")
        
        # 步骤1: 规划
        print("步骤1: 任务规划...")
        plan_result = self.agents["planner"].act(task)
        
        if plan_result["action"] != "plan_created":
            return {"error": "规划失败"}
        
        plan = plan_result["plan"]
        steps = plan_result["steps"]
        
        print(f"规划完成，共{len(steps)}个步骤")
        print(f"计划: {plan}")
        
        # 步骤2: 按步骤执行
        execution_results = []
        
        for i, step in enumerate(steps, 1):
            print(f"\n步骤 {i}: {step['description']}")
            
            # 执行当前步骤
            execution_result = self.agents["executor"].act(step['description'])
            execution_results.append({
                "step": i,
                "description": step['description'],
                "result": execution_result
            })
            
            print(f"执行结果: {execution_result}")
            
            if not execution_result.get("success", False):
                print(f"步骤 {i} 执行失败")
                break
        
        # 步骤3: 汇总结果
        final_result = {
            "original_task": task,
            "plan": plan,
            "execution_results": execution_results,
            "success": all(r["result"].get("success", False) for r in execution_results),
            "total_steps": len(steps),
            "completed_steps": len(execution_results)
        }
        
        return final_result
    
    def get_agent_status(self) -> Dict[str, Any]:
        """获取各个Agent状态"""
        status = {}
        for name, agent in self.agents.items():
            status[name] = {
                "name": agent.name,
                "tools_count": len(agent.tools),
                "conversation_history_length": len(agent.conversation_history)
            }
        return status