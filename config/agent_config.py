"""
Agent配置
"""

# Agent配置
AGENT_CONFIGS = {
    "planner": {
        "type": "planning",
        "max_steps": 10,
        "reasoning_depth": "high",
        "tools": ["web_search", "calculator"]
    },
    "executor": {
        "type": "tool",
        "max_iterations": 5,
        "tools": ["calculator", "file_processor", "web_search"]
    },
    "analyzer": {
        "type": "analysis", 
        "tools": ["data_analysis", "statistics"]
    }
}

# 工具配置
TOOL_CONFIGS = {
    "calculator": {
        "name": "calculator",
        "description": "数学计算工具",
        "keywords": ["计算", "数学", "算数"]
    },
    "web_search": {
        "name": "web_search", 
        "description": "网络搜索工具",
        "keywords": ["搜索", "查询", "查找"],
        "api_key": None  # 需要设置API密钥
    },
    "file_processor": {
        "name": "file_processor",
        "description": "文件处理工具", 
        "keywords": ["文件", "读写", "文档"],
        "workspace": "./workspace"
    }
}

# 多Agent系统配置
MULTI_AGENT_CONFIG = {
    "coordination_strategy": "hierarchical",
    "communication_protocol": "message_passing", 
    "conflict_resolution": "priority_based",
    "max_concurrent_tasks": 3
}

def get_agent_config(agent_type: str = "planner"):
    """获取Agent配置"""
    return AGENT_CONFIGS.get(agent_type, AGENT_CONFIGS["planner"])

def get_tool_config(tool_name: str):
    """获取工具配置"""
    return TOOL_CONFIGS.get(tool_name)

def get_multi_agent_config():
    """获取多Agent系统配置"""
    return MULTI_AGENT_CONFIG