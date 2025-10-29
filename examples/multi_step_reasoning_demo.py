"""
多步推理与规划演示
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from frameworks.orchestration import MultiStepReasoning, TaskOrchestrator
from core.rag.rag_pipeline import RAGPipeline
from core.agents.multi_agent_system import MultiAgentSystem
from core.tools.tool_manager import ToolManager
import json

def setup_reasoning_system():
    """设置推理系统"""
    print("🧠 初始化多步推理系统...")
    
    # 初始化组件
    reasoning_engine = MultiStepReasoning(max_steps=10)
    task_orchestrator = TaskOrchestrator()
    rag_pipeline = RAGPipeline()
    multi_agent_system = MultiAgentSystem()
    tool_manager = ToolManager()
    
    # 注册组件到编排器
    task_orchestrator.register_component("reasoning", reasoning_engine)
    task_orchestrator.register_component("rag", rag_pipeline)
    task_orchestrator.register_component("agents", multi_agent_system)
    task_orchestrator.register_component("tools", tool_manager)
    
    return reasoning_engine, task_orchestrator

def basic_reasoning_demo():
    """基础推理演示"""
    print("\n🔍 基础多步推理演示")
    print("=" * 50)
    
    reasoning_engine, _ = setup_reasoning_system()
    
    test_problems = [
        "如何制定一个有效的人工智能学习计划？",
        "分析气候变化对全球经济的影响",
        "设计一个智能家居系统的架构",
        "制定减少塑料污染的有效策略"
    ]
    
    for i, problem in enumerate(test_problems, 1):
        print(f"\n{i}. 问题: {problem}")
        print("开始多步推理...")
        
        result = reasoning_engine.reason(problem)
        
        print(f"推理完成，共 {result['total_steps']} 步")
        print("推理过程:")
        for step in result['steps']:
            print(f"  步骤 {step['step']+1}: {step['reasoning']}")
        
        print(f"\n最终答案:\n{result['final_answer']}")

def complex_problem_solving():
    """复杂问题解决演示"""
    print("\n🎯 复杂问题解决演示")
    print("=" * 50)
    
    reasoning_engine, orchestrator = setup_reasoning_system()
    
    # 定义复杂问题解决工作流
    def research_workflow(input_data, components):
        """研究工作流"""
        problem = input_data["problem"]
        
        print(f"开始研究: {problem}")
        
        # 步骤1: 问题分析
        reasoning = components["reasoning"]
        analysis = reasoning.reason(f"分析问题: {problem}")
        
        # 步骤2: 信息收集
        rag = components["rag"]
        search_results = rag.query(problem)
        
        # 步骤3: 综合解决方案
        final_solution = f"""
基于分析和研究，针对问题"{problem}"的解决方案:

{analysis['final_answer']}

支持信息:
{search_results['answer'] if search_results['retrieved_count'] > 0 else '无相关参考信息'}
"""
        
        return {
            "problem": problem,
            "analysis_steps": len(analysis['steps']),
            "research_results": search_results['retrieved_count'],
            "solution": final_solution
        }
    
    # 注册工作流
    orchestrator.register_workflow("research", research_workflow)
    
    # 执行复杂问题研究
    research_problems = [
        "人工智能在医疗诊断中的应用前景",
        "区块链技术如何改变金融行业",
        "可再生能源的发展趋势和挑战"
    ]
    
    for problem in research_problems:
        print(f"\n🔬 研究问题: {problem}")
        
        result = orchestrator.execute_workflow("research", {"problem": problem})
        
        if "error" not in result:
            print(f"研究完成!")
            print(f"分析步骤: {result['analysis_steps']}")
            print(f"参考文档: {result['research_results']} 个")
            print(f"\n解决方案:\n{result['solution']}")
        else:
            print(f"研究失败: {result['error']}")

def planning_and_execution_demo():
    """规划与执行演示"""
    print("\n📋 规划与执行演示")
    print("=" * 50)
    
    _, orchestrator = setup_reasoning_system()
    
    def business_plan_workflow(input_data, components):
        """商业计划工作流"""
        business_idea = input_data["idea"]
        
        print(f"为商业想法制定计划: {business_idea}")
        
        # 模拟多步骤规划
        plan_steps = [
            "市场调研和分析",
            "目标客户定位", 
            "产品服务设计",
            "营销策略制定",
            "财务预算规划",
            "风险评估和应对"
        ]
        
        execution_results = []
        for step in plan_steps:
            execution_results.append({
                "step": step,
                "status": "completed",
                "details": f"已完成{step}阶段工作"
            })
        
        return {
            "business_idea": business_idea,
            "plan_steps": plan_steps,
            "execution_results": execution_results,
            "completion_rate": "100%",
            "next_steps": ["寻找投资", "组建团队", "产品开发"]
        }
    
    orchestrator.register_workflow("business_plan", business_plan_workflow)
    
    business_ideas = [
        "基于AI的个性化教育平台",
        "智能健康管理应用",
        "可持续农业技术解决方案"
    ]
    
    for idea in business_ideas:
        print(f"\n💼 商业想法: {idea}")
        
        result = orchestrator.execute_workflow("business_plan", {"idea": idea})
        
        if "error" not in result:
            print("商业计划制定完成!")
            print(f"规划步骤: {len(result['plan_steps'])} 个")
            print(f"完成度: {result['completion_rate']}")
            print("下一步行动:")
            for next_step in result['next_steps']:
                print(f"  • {next_step}")

def adaptive_reasoning_demo():
    """自适应推理演示"""
    print("\n🔄 自适应推理演示")
    print("=" * 50)
    
    reasoning_engine, _ = setup_reasoning_system()
    
    class AdaptiveReasoning:
        """自适应推理器"""
        
        def __init__(self):
            self.reasoning_strategies = {
                "analytical": self._analytical_reasoning,
                "creative": self._creative_reasoning, 
                "practical": self._practical_reasoning
            }
        
        def reason_adaptively(self, problem, context=None):
            """自适应推理"""
            # 根据问题类型选择推理策略
            strategy = self._select_strategy(problem)
            print(f"选择推理策略: {strategy}")
            
            return self.reasoning_strategies[strategy](problem, context)
        
        def _select_strategy(self, problem):
            """选择推理策略"""
            analytical_keywords = ["分析", "研究", "评估", "比较"]
            creative_keywords = ["创意", "设计", "发明", "创新"] 
            practical_keywords = ["解决", "实施", "执行", "计划"]
            
            if any(keyword in problem for keyword in analytical_keywords):
                return "analytical"
            elif any(keyword in problem for keyword in creative_keywords):
                return "creative"
            else:
                return "practical"
        
        def _analytical_reasoning(self, problem, context):
            """分析性推理"""
            steps = [
                {"step": 0, "reasoning": f"深入分析问题: {problem}", "action": "analyze"},
                {"step": 1, "reasoning": "收集相关数据和证据", "action": "gather_data"},
                {"step": 2, "reasoning": "识别关键因素和模式", "action": "identify_patterns"},
                {"step": 3, "reasoning": "得出基于证据的结论", "action": "conclude", "completed": True}
            ]
            return {"steps": steps, "strategy": "analytical"}
        
        def _creative_reasoning(self, problem, context):
            """创造性推理"""
            steps = [
                {"step": 0, "reasoning": f"理解创意需求: {problem}", "action": "understand"},
                {"step": 1, "reasoning": "进行头脑风暴和创意生成", "action": "brainstorm"},
                {"step": 2, "reasoning": "评估和筛选创意方案", "action": "evaluate"},
                {"step": 3, "reasoning": "完善和优化最终方案", "action": "refine", "completed": True}
            ]
            return {"steps": steps, "strategy": "creative"}
        
        def _practical_reasoning(self, problem, context):
            """实践性推理"""
            steps = [
                {"step": 0, "reasoning": f"明确实际问题: {problem}", "action": "clarify"},
                {"step": 1, "reasoning": "制定具体行动计划", "action": "plan"},
                {"step": 2, "reasoning": "识别资源和约束条件", "action": "assess_resources"},
                {"step": 3, "reasoning": "制定执行时间表", "action": "schedule", "completed": True}
            ]
            return {"steps": steps, "strategy": "practical"}
    
    adaptive_reasoner = AdaptiveReasoning()
    
    test_problems = [
        "分析当前人工智能技术的发展趋势",
        "设计一个创新的智能家居产品",
        "解决城市交通拥堵问题的具体方案"
    ]
    
    for problem in test_problems:
        print(f"\n🤔 问题: {problem}")
        result = adaptive_reasoner.reason_adaptively(problem)
        
        print("推理步骤:")
        for step in result["steps"]:
            print(f"  {step['action']}: {step['reasoning']}")

if __name__ == "__main__":
    basic_reasoning_demo()
    complex_problem_solving()
    planning_and_execution_demo()
    adaptive_reasoning_demo()