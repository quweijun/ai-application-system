"""
Web界面演示 - 基于Gradio
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import gradio as gr
import json
from core.rag.rag_pipeline import RAGPipeline
from core.agents.multi_agent_system import MultiAgentSystem
from core.tools.tool_manager import ToolManager
from frameworks.orchestration import MultiStepReasoning

class AIApplicationWebUI:
    """AI应用系统Web界面"""
    
    def __init__(self):
        print("🌐 初始化AI应用系统Web界面...")
        
        # 初始化系统组件
        self.rag_pipeline = RAGPipeline()
        self.multi_agent_system = MultiAgentSystem()
        self.tool_manager = ToolManager()
        self.reasoning_engine = MultiStepReasoning()
        
        # 为Agent分配工具
        tools = self.tool_manager.list_tools()
        tool_objects = [self.tool_manager.get_tool(tool['name']) for tool in tools]
        self.multi_agent_system.assign_tools_to_executor(tool_objects)
        
        # 系统状态
        self.conversation_history = []
    
    def rag_interface(self, question, history):
        """RAG系统界面"""
        if not question.strip():
            return "", history
        
        try:
            # 执行RAG查询
            result = self.rag_pipeline.query(question)
            
            # 格式化响应
            response = f"**回答:** {result['answer']}\n\n"
            if result['sources']:
                response += "**参考来源:**\n"
                for i, source in enumerate(result['sources'], 1):
                    response += f"{i}. {source.get('title', '未知标题')}\n"
            
            # 更新历史
            history.append((question, response))
            
            return "", history
        
        except Exception as e:
            error_msg = f"错误: {str(e)}"
            history.append((question, error_msg))
            return "", history
    
    def agent_interface(self, task, history):
        """Agent系统界面"""
        if not task.strip():
            return "", history
        
        try:
            # 执行Agent任务
            result = self.multi_agent_system.execute_complex_task(task)
            
            # 格式化响应
            if result['success']:
                response = f"**✅ 任务执行成功!**\n\n"
                response += f"**任务:** {result['original_task']}\n"
                response += f"**完成步骤:** {result['completed_steps']}/{result['total_steps']}\n\n"
                
                response += "**执行详情:**\n"
                for exec_result in result['execution_results']:
                    step_info = exec_result['step']
                    step_desc = exec_result['description']
                    tool_result = exec_result['result']
                    
                    response += f"- **步骤 {step_info}:** {step_desc}\n"
                    if tool_result.get('success') and tool_result.get('result'):
                        response += f"  结果: {tool_result['result']}\n"
            else:
                response = f"**❌ 任务执行失败**\n\n"
                if result.get('error'):
                    response += f"错误: {result['error']}"
            
            # 更新历史
            history.append((task, response))
            
            return "", history
        
        except Exception as e:
            error_msg = f"错误: {str(e)}"
            history.append((task, error_msg))
            return "", history
    
    def reasoning_interface(self, problem, history):
        """推理系统界面"""
        if not problem.strip():
            return "", history
        
        try:
            # 执行多步推理
            result = self.reasoning_engine.reason(problem)
            
            # 格式化响应
            response = f"**🤔 问题:** {problem}\n\n"
            response += f"**推理步骤:** {result['total_steps']}\n\n"
            
            response += "**推理过程:**\n"
            for step in result['steps']:
                response += f"{step['step']+1}. {step['reasoning']}\n"
            
            response += f"\n**最终答案:**\n{result['final_answer']}"
            
            # 更新历史
            history.append((problem, response))
            
            return "", history
        
        except Exception as e:
            error_msg = f"错误: {str(e)}"
            history.append((problem, error_msg))
            return "", history
    
    def system_status_interface(self):
        """系统状态界面"""
        try:
            # 获取系统状态
            agent_status = self.multi_agent_system.get_agent_status()
            tools = self.tool_manager.list_tools()
            
            status_html = """
            <div style="font-family: Arial, sans-serif;">
                <h2>🖥️ 系统状态面板</h2>
            """
            
            # Agent状态
            status_html += "<h3>🤖 Agent状态</h3>"
            for agent_name, status in agent_status.items():
                status_html += f"""
                <div style="background: #f0f0f0; padding: 10px; margin: 5px; border-radius: 5px;">
                    <strong>{agent_name}</strong>: {status['name']}<br>
                    工具数量: {status['tools_count']}<br>
                    对话历史: {status['conversation_history_length']} 条
                </div>
                """
            
            # 工具状态
            status_html += "<h3>🔧 可用工具</h3>"
            for tool in tools:
                status_html += f"""
                <div style="background: #e8f4fd; padding: 8px; margin: 5px; border-radius: 5px;">
                    <strong>{tool['name']}</strong>: {tool['description']}<br>
                    关键词: {', '.join(tool['keywords'])}
                </div>
                """
            
            status_html += "</div>"
            return status_html
        
        except Exception as e:
            return f"<div>错误获取系统状态: {str(e)}</div>"
    
    def create_interface(self):
        """创建Web界面"""
        with gr.Blocks(
            title="AI应用系统",
            theme=gr.themes.Soft(),
            css="""
            .gradio-container {
                max-width: 1200px !important;
            }
            """
        ) as demo:
            gr.Markdown("""
            # 🚀 AI应用系统
            基于RAG、Agent架构和工具调用的完整AI应用解决方案
            """)
            
            with gr.Tab("💬 RAG智能问答"):
                with gr.Row():
                    with gr.Column(scale=2):
                        rag_chatbot = gr.Chatbot(
                            label="RAG对话",
                            height=500,
                            show_copy_button=True
                        )
                        rag_input = gr.Textbox(
                            label="输入问题",
                            placeholder="请输入关于知识库的问题...",
                            lines=2
                        )
                        with gr.Row():
                            rag_submit = gr.Button("发送", variant="primary")
                            rag_clear = gr.Button("清空对话")
                    
                    with gr.Column(scale=1):
                        gr.Markdown("""
                        ### RAG系统说明
                        - 基于检索增强生成的智能问答
                        - 从知识库中检索相关信息
                        - 生成准确、有依据的回答
                        - 支持多文档来源显示
                        """)
                
                rag_submit.click(
                    self.rag_interface,
                    inputs=[rag_input, rag_chatbot],
                    outputs=[rag_input, rag_chatbot]
                )
                rag_clear.click(lambda: [], outputs=[rag_chatbot])
            
            with gr.Tab("🤖 Agent任务执行"):
                with gr.Row():
                    with gr.Column(scale=2):
                        agent_chatbot = gr.Chatbot(
                            label="Agent任务执行",
                            height=500,
                            show_copy_button=True
                        )
                        agent_input = gr.Textbox(
                            label="输入任务",
                            placeholder="请输入需要执行的任务...",
                            lines=2
                        )
                        with gr.Row():
                            agent_submit = gr.Button("执行任务", variant="primary")
                            agent_clear = gr.Button("清空记录")
                    
                    with gr.Column(scale=1):
                        gr.Markdown("""
                        ### Agent系统说明
                        - 多Agent协作完成任务
                        - 自动工具调用和执行
                        - 任务分解和规划
                        - 实时执行状态监控
                        """)
                
                agent_submit.click(
                    self.agent_interface,
                    inputs=[agent_input, agent_chatbot],
                    outputs=[agent_input, agent_chatbot]
                )
                agent_clear.click(lambda: [], outputs=[agent_chatbot])
            
            with gr.Tab("🔍 多步推理"):
                with gr.Row():
                    with gr.Column(scale=2):
                        reasoning_chatbot = gr.Chatbot(
                            label="推理过程",
                            height=500,
                            show_copy_button=True
                        )
                        reasoning_input = gr.Textbox(
                            label="输入复杂问题",
                            placeholder="请输入需要深度推理的复杂问题...",
                            lines=3
                        )
                        with gr.Row():
                            reasoning_submit = gr.Button("开始推理", variant="primary")
                            reasoning_clear = gr.Button("清空推理")
                    
                    with gr.Column(scale=1):
                        gr.Markdown("""
                        ### 推理系统说明
                        - 多步骤逻辑推理
                        - 复杂问题分解
                        - 思维过程可视化
                        - 自适应推理策略
                        """)
                
                reasoning_submit.click(
                    self.reasoning_interface,
                    inputs=[reasoning_input, reasoning_chatbot],
                    outputs=[reasoning_input, reasoning_chatbot]
                )
                reasoning_clear.click(lambda: [], outputs=[reasoning_chatbot])
            
            with gr.Tab("📊 系统状态"):
                status_display = gr.HTML()
                refresh_btn = gr.Button("刷新状态", variant="secondary")
                
                refresh_btn.click(
                    self.system_status_interface,
                    outputs=[status_display]
                )
                
                # 初始加载状态
                demo.load(
                    self.system_status_interface,
                    outputs=[status_display]
                )
            
            with gr.Tab("📚 使用指南"):
                gr.Markdown("""
                ## 🎯 系统使用指南
                
                ### 💬 RAG智能问答
                - 输入关于知识库的问题
                - 系统会检索相关信息并生成回答
                - 显示参考来源和置信度
                
                ### 🤖 Agent任务执行  
                - 输入需要执行的具体任务
                - Agent会自动分解任务并调用工具
                - 实时显示执行步骤和结果
                
                ### 🔍 多步推理
                - 输入复杂的分析性问题
                - 系统会展示完整的推理过程
                - 适合需要深度思考的问题
                
                ### 🔧 支持的工具
                - 计算器: 数学计算
                - 网络搜索: 信息查询  
                - 文件处理: 文档读写
                - 更多工具持续增加中...
                
                ### 💡 使用技巧
                1. 问题描述越具体，回答越准确
                2. 复杂任务可以分步骤执行
                3. 关注系统状态确保组件正常运行
                4. 及时清理对话历史保持界面流畅
                """)
        
        return demo

def main():
    """启动Web界面"""
    web_ui = AIApplicationWebUI()
    demo = web_ui.create_interface()
    
    print("🚀 启动AI应用系统Web界面...")
    print("📧 访问 http://localhost:7860 查看界面")
    
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )

if __name__ == "__main__":
    main()