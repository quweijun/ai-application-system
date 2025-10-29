"""
可视化工具
"""

import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict, Any
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import networkx as nx

class SystemVisualizer:
    """系统可视化工具"""
    
    def __init__(self):
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def plot_agent_workflow(self, workflow_data: Dict[str, Any], save_path: str = None):
        """绘制Agent工作流"""
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # 创建有向图
        G = nx.DiGraph()
        
        # 添加节点和边
        for step in workflow_data.get("steps", []):
            node_id = f"Step_{step['step']}"
            G.add_node(node_id, label=step['action'])
            
            if step['step'] > 0:
                prev_node = f"Step_{step['step']-1}"
                G.add_edge(prev_node, node_id)
        
        # 绘制图形
        pos = nx.spring_layout(G)
        labels = nx.get_node_attributes(G, 'label')
        
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                              node_size=2000, alpha=0.7)
        nx.draw_networkx_edges(G, pos, edge_color='gray', 
                              arrows=True, arrowsize=20)
        nx.draw_networkx_labels(G, pos, labels, font_size=8)
        
        plt.title("Agent工作流程图")
        plt.axis('off')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_rag_performance(self, query_results: List[Dict], save_path: str = None):
        """绘制RAG性能图表"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # 1. 检索文档数量分布
        doc_counts = [result.get('retrieved_count', 0) for result in query_results]
        ax1.hist(doc_counts, bins=10, alpha=0.7, color='skyblue')
        ax1.set_title('检索文档数量分布')
        ax1.set_xlabel('文档数量')
        ax1.set_ylabel('频次')
        
        # 2. 回答长度分布
        answer_lengths = [len(result.get('answer', '')) for result in query_results]
        ax2.hist(answer_lengths, bins=10, alpha=0.7, color='lightgreen')
        ax2.set_title('回答长度分布')
        ax2.set_xlabel('回答长度')
        ax2.set_ylabel('频次')
        
        # 3. 来源数量统计
        source_counts = [len(result.get('sources', [])) for result in query_results]
        ax3.bar(range(len(source_counts)), source_counts, alpha=0.7, color='orange')
        ax3.set_title('来源数量统计')
        ax3.set_xlabel('查询序号')
        ax3.set_ylabel('来源数量')
        
        # 4. 查询成功率
        success_rate = sum(1 for r in query_results if r.get('retrieved_count', 0) > 0) / len(query_results)
        ax4.pie([success_rate, 1-success_rate], 
               labels=['成功', '失败'], 
               autopct='%1.1f%%', 
               colors=['lightcoral', 'lightgray'])
        ax4.set_title('查询成功率')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def create_interactive_metrics(self, metrics_data: Dict[str, Any]):
        """创建交互式指标面板"""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=['响应时间', '准确率', '资源使用', '任务完成率'],
            specs=[[{"type": "indicator"}, {"type": "indicator"}],
                   [{"type": "indicator"}, {"type": "indicator"}]]
        )
        
        # 响应时间仪表盘
        fig.add_trace(go.Indicator(
            mode = "gauge+number+delta",
            value = metrics_data.get('response_time', 0),
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "平均响应时间(ms)"},
            gauge = {'axis': {'range': [None, 1000]},
                    'bar': {'color': "darkblue"},
                    'steps': [{'range': [0, 500], 'color': "lightgray"},
                             {'range': [500, 800], 'color': "gray"}],
                    'threshold': {'line': {'color': "red", 'width': 4},
                                 'thickness': 0.75, 'value': 900}}),
            row=1, col=1)
        
        # 准确率仪表盘
        fig.add_trace(go.Indicator(
            mode = "gauge+number",
            value = metrics_data.get('accuracy', 0) * 100,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "准确率(%)"},
            gauge = {'axis': {'range': [0, 100]},
                    'bar': {'color': "darkgreen"},
                    'steps': [{'range': [0, 60], 'color': "red"},
                             {'range': [60, 80], 'color': "yellow"},
                             {'range': [80, 100], 'color': "green"}]}),
            row=1, col=2)
        
        fig.update_layout(height=400, margin=dict(t=50, b=50, l=50, r=50))
        fig.show()

def create_system_dashboard(system_status: Dict[str, Any]):
    """创建系统状态仪表盘"""
    components = list(system_status.keys())
    status_values = [1 if status['active'] else 0 for status in system_status.values()]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(components, status_values, color=['green' if v else 'red' for v in status_values])
    
    ax.set_title('系统组件状态')
    ax.set_ylabel('状态 (1=活跃, 0=未激活)')
    ax.set_xticklabels(components, rotation=45, ha='right')
    
    # 添加数值标签
    for bar, value in zip(bars, status_values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
               f'{value}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.show()