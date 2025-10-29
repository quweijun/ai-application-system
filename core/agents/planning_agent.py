from .base_agent import BaseAgent
from typing import Dict, Any, List
import re

class PlanningAgent(BaseAgent):
    """规划Agent - 负责多步推理和任务分解"""
    
    def __init__(self, name: str = "Planner", model=None, tools: List = None):
        super().__init__(name, model, tools)
        self.plans = {}
    
    def think(self, input_text: str) -> str:
        """思考并制定计划"""
        
        planning_prompt = f"""
        你是一个任务规划专家。请分析以下任务，并将其分解为具体的执行步骤。
        
        任务: {input_text}
        
        请按照以下格式输出计划：
        1. 第一步：具体描述
        2. 第二步：具体描述
        ...
        
        确保步骤清晰、可执行。
        """
        
        # 这里应该调用模型生成计划
        # 简化实现
        if "研究" in input_text or "分析" in input_text:
            plan = """1. 信息收集：搜索相关的最新信息
2. 数据整理：整理收集到的信息
3. 分析总结：基于信息进行分析并得出结论
4. 报告生成：撰写分析报告"""
        elif "计算" in input_text:
            plan = """1. 理解问题：分析计算需求
2. 选择工具：确定合适的计算方法
3. 执行计算：进行具体计算
4. 验证结果：检查计算准确性"""
        else:
            plan = """1. 理解任务：明确任务要求
2. 执行操作：完成具体任务
3. 检查结果：验证任务完成质量"""
        
        return plan
    
    def act(self, input_text: str) -> Dict[str, Any]:
        """执行规划"""
        plan = self.think(input_text)
        steps = self._parse_plan(plan)
        
        self.plans[input_text] = {
            "original_task": input_text,
            "plan": plan,
            "steps": steps,
            "current_step": 0,
            "completed": False
        }
        
        return {
            "action": "plan_created",
            "plan": plan,
            "steps": steps,
            "current_step": 0,
            "total_steps": len(steps)
        }
    
    def _parse_plan(self, plan_text: str) -> List[Dict[str, str]]:
        """解析计划文本为步骤列表"""
        steps = []
        lines = plan_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if re.match(r'^\d+\.', line):
                step_num = re.findall(r'^\d+', line)[0]
                step_desc = re.sub(r'^\d+\.\s*', '', line)
                steps.append({
                    "step": int(step_num),
                    "description": step_desc
                })
        
        return steps
    
    def get_next_step(self, task: str) -> Dict[str, Any]:
        """获取下一个步骤"""
        if task not in self.plans:
            return {"error": "任务不存在"}
        
        plan = self.plans[task]
        current_step = plan["current_step"]
        
        if current_step >= len(plan["steps"]):
            plan["completed"] = True
            return {"action": "task_completed", "task": task}
        
        next_step = plan["steps"][current_step]
        plan["current_step"] += 1
        
        return {
            "action": "execute_step",
            "step": next_step,
            "progress": f"{current_step + 1}/{len(plan['steps'])}"
        }