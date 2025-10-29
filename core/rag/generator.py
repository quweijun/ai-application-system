from typing import List, Dict, Any
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

class RAGGenerator:
    """RAG生成器"""
    
    def __init__(self, model_name: str = "Qwen/Qwen2-1.5B-Instruct"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            device_map="auto",
            trust_remote_code=True
        )
        
        # 设置pad_token
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
    
    def generate(self, query: str, context: List[str], max_length: int = 1024) -> str:
        """基于检索到的上下文生成回答"""
        
        # 构建提示词
        context_text = "\n\n".join([f"来源 {i+1}: {ctx}" for i, ctx in enumerate(context)])
        
        prompt = f"""基于以下提供的参考信息，请回答问题。如果参考信息不足以回答问题，请说明你不知道。

参考信息:
{context_text}

问题: {query}

请给出详细、准确的回答:"""
        
        # 生成回答
        # inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=4096)
        
        # with torch.no_grad():
        #     outputs = self.model.generate(
        #         **inputs,
        #         max_length=max_length,
        #         temperature=0.7,
        #         do_sample=True,
        #         pad_token_id=self.tokenizer.eos_token_id
        #     )
        # 1. 将输入编码为 tensor
        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=4096
        )
        # 2. 将输入移动到模型所在设备（兼容 device_map="auto"）
        # input从tokenizer获取，默认在CPU上，现在移动到GPU设备上，负责会报错提示inputs和模型不在统一设备
        device = self.model.device
        inputs = {k: v.to(device) for k, v in inputs.items()}

        # 3. 禁用梯度计算，提高推理速度
        with torch.no_grad():
          outputs = self.model.generate(
            **inputs,
            max_length=max_length,
            temperature=0.7,
            do_sample=True,
            pad_token_id=self.tokenizer.eos_token_id
        )
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # 提取生成的回答部分
        if "回答:" in response:
            response = response.split("回答:")[-1].strip()
        
        return response

    def generate_with_sources(self, query: str, retrieved_docs: List[Dict], max_length: int = 1024) -> Dict[str, Any]:
        """生成回答并包含来源信息"""
        context = [doc['content'] for doc in retrieved_docs]
        sources = [doc['metadata'] for doc in retrieved_docs]
        
        answer = self.generate(query, context, max_length)
        
        return {
            "answer": answer,
            "sources": sources,
            "retrieved_count": len(retrieved_docs)
        }