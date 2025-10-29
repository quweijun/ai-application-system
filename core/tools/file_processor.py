from .base_tool import BaseTool
import os
import json
from typing import Dict, Any, List

class FileProcessorTool(BaseTool):
    """文件处理工具"""
    
    def __init__(self, workspace: str = "./workspace"):
        super().__init__(
            name="file_processor",
            description="读写文件，管理文档",
            keywords=["文件", "读取", "写入", "保存", "文档", "txt", "json"]
        )
        self.workspace = workspace
        os.makedirs(workspace, exist_ok=True)
    
    def execute(self, input_text: str) -> Dict[str, Any]:
        """执行文件操作"""
        try:
            # 解析操作类型
            if "读取" in input_text or "读取文件" in input_text:
                return self._read_file(input_text)
            elif "写入" in input_text or "保存" in input_text:
                return self._write_file(input_text)
            elif "列出" in input_text or "文件列表" in input_text:
                return self._list_files()
            else:
                return {
                    "tool": self.name,
                    "input": input_text,
                    "error": "无法识别的文件操作",
                    "success": False
                }
        except Exception as e:
            return {
                "tool": self.name,
                "input": input_text,
                "error": str(e),
                "success": False
            }
    
    def _read_file(self, text: str) -> Dict[str, Any]:
        """读取文件"""
        # 提取文件名
        filename = self._extract_filename(text)
        filepath = os.path.join(self.workspace, filename)
        
        if not os.path.exists(filepath):
            return {
                "tool": self.name,
                "action": "read_file",
                "filename": filename,
                "error": "文件不存在",
                "success": False
            }
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            "tool": self.name,
            "action": "read_file",
            "filename": filename,
            "content": content,
            "success": True
        }
    
    def _write_file(self, text: str) -> Dict[str, Any]:
        """写入文件"""
        # 简化实现 - 实际应该更智能地解析
        lines = text.split('\n')
        filename = None
        content_lines = []
        
        for line in lines:
            if "文件" in line and "：" in line:
                filename = line.split("：")[1].strip()
            else:
                content_lines.append(line)
        
        if not filename:
            filename = "default.txt"
        
        filepath = os.path.join(self.workspace, filename)
        content = '\n'.join(content_lines)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            "tool": self.name,
            "action": "write_file",
            "filename": filename,
            "content_length": len(content),
            "success": True
        }
    
    def _list_files(self) -> Dict[str, Any]:
        """列出工作区文件"""
        files = os.listdir(self.workspace)
        file_info = []
        
        for file in files:
            filepath = os.path.join(self.workspace, file)
            if os.path.isfile(filepath):
                size = os.path.getsize(filepath)
                file_info.append({
                    "name": file,
                    "size": size,
                    "type": "file"
                })
        
        return {
            "tool": self.name,
            "action": "list_files",
            "files": file_info,
            "count": len(file_info),
            "success": True
        }
    
    def _extract_filename(self, text: str) -> str:
        """从文本中提取文件名"""
        # 简单实现
        if "文件" in text:
            parts = text.split("文件")
            if len(parts) > 1:
                return parts[1].strip().split()[0]
        return "document.txt"