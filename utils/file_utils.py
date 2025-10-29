"""
文件工具函数
"""

import os
import json
import yaml
from typing import Dict, Any, List
import chardet

def read_text_file(file_path: str, encoding: str = None) -> str:
    """读取文本文件"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    if encoding is None:
        # 自动检测编码
        with open(file_path, 'rb') as f:
            raw_data = f.read()
            encoding = chardet.detect(raw_data)['encoding']
    
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            return f.read()
    except UnicodeDecodeError:
        # 尝试其他编码
        for enc in ['utf-8', 'gbk', 'latin-1']:
            try:
                with open(file_path, 'r', encoding=enc) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        raise

def read_json_file(file_path: str) -> Dict[str, Any]:
    """读取JSON文件"""
    content = read_text_file(file_path)
    return json.loads(content)

def read_yaml_file(file_path: str) -> Dict[str, Any]:
    """读取YAML文件"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def write_text_file(file_path: str, content: str, encoding: str = 'utf-8'):
    """写入文本文件"""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding=encoding) as f:
        f.write(content)

def write_json_file(file_path: str, data: Dict[str, Any], indent: int = 2):
    """写入JSON文件"""
    write_text_file(file_path, json.dumps(data, ensure_ascii=False, indent=indent))

def list_files(directory: str, extensions: List[str] = None) -> List[str]:
    """列出目录中的文件"""
    if not os.path.exists(directory):
        return []
    
    all_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if extensions is None or any(file.endswith(ext) for ext in extensions):
                all_files.append(os.path.join(root, file))
    
    return all_files

def get_file_size(file_path: str) -> int:
    """获取文件大小（字节）"""
    return os.path.getsize(file_path)

def safe_filename(filename: str) -> str:
    """生成安全的文件名"""
    # 替换不安全的字符
    unsafe_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in unsafe_chars:
        filename = filename.replace(char, '_')
    return filename