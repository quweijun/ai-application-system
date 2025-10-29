"""
文本处理工具
"""

import re
import jieba
from typing import List, Dict, Any
from collections import Counter
import hashlib

class TextProcessor:
    """文本处理器"""
    
    def __init__(self):
        # 初始化jieba
        jieba.initialize()
    
    def clean_text(self, text: str) -> str:
        """清理文本"""
        # 移除多余空白字符
        text = re.sub(r'\s+', ' ', text)
        # 移除特殊字符但保留中文和基本标点
        text = re.sub(r'[^\w\s\u4e00-\u9fff，。！？；：（）《》【】]', '', text)
        return text.strip()
    
    def segment_chinese(self, text: str) -> List[str]:
        """中文分词"""
        return list(jieba.cut(text))
    
    def extract_keywords(self, text: str, top_k: int = 10) -> List[str]:
        """提取关键词"""
        words = self.segment_chinese(text)
        
        # 停用词列表
        stop_words = {
            '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', 
            '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', 
            '没有', '看', '好', '自己', '这'
        }
        
        # 过滤
        filtered_words = [
            word for word in words 
            if len(word) > 1 and word not in stop_words
        ]
        
        # 统计词频
        word_freq = Counter(filtered_words)
        return [word for word, freq in word_freq.most_common(top_k)]
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """计算文本相似度（基于Jaccard）"""
        words1 = set(self.segment_chinese(text1))
        words2 = set(self.segment_chinese(text2))
        
        intersection = words1 & words2
        union = words1 | words2
        
        return len(intersection) / len(union) if union else 0
    
    def text_hash(self, text: str) -> str:
        """生成文本哈希"""
        return hashlib.md5(text.encode('utf-8')).hexdigest()
    
    def split_into_sentences(self, text: str) -> List[str]:
        """分割成句子"""
        # 中文句子分割
        sentences = re.split(r'[。！？!?]', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def truncate_text(self, text: str, max_length: int, suffix: str = "...") -> str:
        """截断文本"""
        if len(text) <= max_length:
            return text
        
        return text[:max_length - len(suffix)] + suffix

class PromptTemplate:
    """提示词模板"""
    
    def __init__(self, template: str):
        self.template = template
    
    def format(self, **kwargs) -> str:
        """格式化提示词"""
        return self.template.format(**kwargs)

# 预定义提示词模板
RAG_PROMPT_TEMPLATE = PromptTemplate("""
基于以下参考信息回答问题。如果参考信息不足以回答问题，请说明你不知道。

参考信息:
{context}

问题: {question}

请给出详细、准确的回答:
""")

PLANNING_PROMPT_TEMPLATE = PromptTemplate("""
请将以下任务分解为具体的执行步骤：

任务: {task}

请按照以下格式输出计划：
1. 第一步：具体描述
2. 第二步：具体描述
...

确保步骤清晰、可执行。
""")