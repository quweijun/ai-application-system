"""
基础RAG系统演示
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.rag.rag_pipeline import RAGPipeline
from utils.file_utils import write_text_file
import json

def setup_sample_data():
    """设置示例数据"""
    sample_documents = [
        {
            "content": """
            人工智能是计算机科学的一个分支，旨在创造能够执行通常需要人类智能的任务的机器。
            这些任务包括视觉感知、语音识别、决策制定和语言翻译。
            """,
            "source": "AI基础概念",
            "title": "人工智能定义"
        },
        {
            "content": """
            机器学习是人工智能的一个子集，它使计算机能够在没有明确编程的情况下学习和改进。
            常见的机器学习算法包括线性回归、决策树、支持向量机和神经网络。
            """,
            "source": "ML基础教程", 
            "title": "机器学习概述"
        },
        {
            "content": """
            深度学习是机器学习的一个分支，使用具有多个处理层的神经网络。
            它在图像识别、自然语言处理和语音识别等领域取得了突破性进展。
            """,
            "source": "深度学习指南",
            "title": "深度学习介绍"
        },
        {
            "content": """
            大型语言模型如GPT系列是基于Transformer架构的神经网络。
            它们通过在大规模文本数据上进行预训练，能够生成类似人类的文本。
            """,
            "source": "LLM技术文档",
            "title": "大型语言模型"
        },
        {
            "content": """
            RAG（检索增强生成）系统结合了信息检索和文本生成。
            它首先从知识库中检索相关信息，然后基于这些信息生成回答。
            """,
            "source": "RAG系统说明",
            "title": "RAG系统原理"
        }
    ]
    
    # 保存示例文档
    os.makedirs("knowledge_base/documents", exist_ok=True)
    for i, doc in enumerate(sample_documents):
        filename = f"knowledge_base/documents/sample_doc_{i+1}.txt"
        write_text_file(filename, doc["content"])
    
    return sample_documents

def basic_rag_demo():
    """基础RAG演示"""
    print("🚀 启动基础RAG系统演示")
    print("=" * 50)
    
    # 1. 设置示例数据
    print("1. 设置示例数据...")
    sample_docs = setup_sample_data()
    
    # 2. 初始化RAG流水线
    print("2. 初始化RAG流水线...")
    rag_pipeline = RAGPipeline()
    
    # 3. 添加文档到知识库
    print("3. 添加文档到知识库...")
    rag_pipeline.add_documents(sample_docs)
    
    # 4. 测试查询
    print("4. 测试查询...")
    test_questions = [
        "什么是人工智能？",
        "机器学习和深度学习有什么区别？", 
        "RAG系统是如何工作的？",
        "大型语言模型基于什么架构？"
    ]
    
    print("\n📝 测试查询结果:")
    print("-" * 50)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. 问题: {question}")
        result = rag_pipeline.query(question)
        
        print(f"   回答: {result['answer']}")
        print(f"   检索文档数: {result['retrieved_count']}")
        
        if result['sources']:
            print("   来源:")
            for source in result['sources']:
                print(f"     - {source.get('title', '未知')}")
    
    # 5. 批量查询演示
    print("\n5. 批量查询演示...")
    batch_results = rag_pipeline.batch_query(test_questions[:2], top_k=2)
    
    print("\n📊 批量查询统计:")
    for result in batch_results:
        print(f"   问题: {result['question'][:30]}...")
        print(f"   回答长度: {len(result['answer'])} 字符")
        print(f"   检索数: {result['retrieved_count']}")
        print()

def interactive_rag_demo():
    """交互式RAG演示"""
    print("\n🎯 交互式RAG演示")
    print("输入 'quit' 退出交互")
    print("-" * 50)
    
    # 初始化RAG系统
    rag_pipeline = RAGPipeline()
    
    while True:
        try:
            question = input("\n请输入问题: ").strip()
            
            if question.lower() in ['quit', 'exit', '退出']:
                print("感谢使用RAG系统！")
                break
            
            if question:
                print("思考中...")
                result = rag_pipeline.query(question)
                
                print(f"\n🤖 回答: {result['answer']}")
                print(f"📚 参考文档: {result['retrieved_count']} 个")
                
                if result['sources']:
                    print("来源信息:")
                    for i, source in enumerate(result['sources'], 1):
                        print(f"  {i}. {source.get('title', '未知标题')}")
        
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            print(f"错误: {e}")

if __name__ == "__main__":
    basic_rag_demo()
    interactive_rag_demo()