"""
系统配置
"""

import os
from typing import Dict, Any

# 系统路径配置
PATH_CONFIG = {
    "knowledge_base": "./knowledge_base",
    "vector_db": "./knowledge_base/vector_db", 
    "documents": "./knowledge_base/documents",
    "workspace": "./workspace",
    "models": "./models",
    "logs": "./logs"
}

# 系统性能配置
PERFORMANCE_CONFIG = {
    "max_workers": 4,
    "batch_size": 32,
    "cache_enabled": True,
    "cache_ttl": 3600,  # 1小时
    "timeout": 30
}

# API配置
API_CONFIG = {
    "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
    "serper_api_key": os.getenv("SERPER_API_KEY", ""),
    "max_retries": 3,
    "retry_delay": 1
}

# 日志配置
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "./logs/system.log"
}

def ensure_directories():
    """确保所有目录存在"""
    for path in PATH_CONFIG.values():
        os.makedirs(path, exist_ok=True)
    print("所有系统目录已创建")

def get_path_config() -> Dict[str, str]:
    """获取路径配置"""
    return PATH_CONFIG

def get_performance_config() -> Dict[str, Any]:
    """获取性能配置"""
    return PERFORMANCE_CONFIG

def get_api_config() -> Dict[str, Any]:
    """获取API配置"""
    return API_CONFIG