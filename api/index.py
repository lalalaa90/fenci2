#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vercel serverless function entry point
"""

import os
import sys
import json
import time
from flask import Flask, request, jsonify
import jieba
import jieba.posseg as pseg

# 创建Flask应用
app = Flask(__name__)

# 初始化jieba分词器
print("正在初始化jieba分词器...")
try:
    # 加载自定义词典
    dict_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'dictionaries', 'MASTER_DICTIONARY.txt')
    if os.path.exists(dict_path):
        jieba.load_userdict(dict_path)
        print(f"已加载自定义词典: {dict_path}")
    
    # 加载停用词
    stopwords_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'dictionaries', 'STOPWORDS.txt')
    stopwords = set()
    if os.path.exists(stopwords_path):
        with open(stopwords_path, 'r', encoding='utf-8') as f:
            stopwords = set(line.strip() for line in f if line.strip())
        print(f"已加载停用词: {len(stopwords)}个")
    
    print("jieba分词器初始化完成！")
except Exception as e:
    print(f"词典加载失败: {e}")
    stopwords = set()

def segment_text_advanced(text):
    """高级分词算法"""
    try:
        # 使用jieba进行分词
        words = jieba.lcut(text)
        
        # 过滤停用词
        filtered_words = [word for word in words if word.strip() and word not in stopwords]
        
        return filtered_words
    except Exception as e:
        print(f"分词错误: {e}")
        return []

def segment_text_precise(text):
    """精确分词算法"""
    try:
        # 使用jieba精确模式
        words = jieba.lcut(text, cut_all=False)
        
        # 过滤停用词
        filtered_words = [word for word in words if word.strip() and word not in stopwords]
        
        return filtered_words
    except Exception as e:
        print(f"精确分词错误: {e}")
        return []

@app.route('/')
def index():
    """主页面"""
    return jsonify({
        'status': 'success',
        'message': '中文分词API服务运行正常',
        'endpoints': {
            'POST /api/segment': '分词接口',
            'GET /': '服务状态'
        }
    })

@app.route('/api/segment', methods=['POST'])
def api_segment():
    """分词API接口"""
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'status': 'error',
                'message': '请提供要分词的文本'
            }), 400
        
        text = data['text'].strip()
        if not text:
            return jsonify({
                'status': 'error',
                'message': '文本内容不能为空'
            }), 400
        
        algorithm = data.get('algorithm', 'advanced')
        
        # 执行分词
        start_time = time.time()
        
        if algorithm == 'advanced':
            words = segment_text_advanced(text)
        elif algorithm == 'precise':
            words = segment_text_precise(text)
        else:
            words = segment_text_advanced(text)
        
        processing_time = time.time() - start_time
        segmented_text = ' '.join(words)
        
        result = {
            'status': 'success',
            'words': words,
            'stats': {
                'total_words': len(words),
                'unique_words': len(set(words)),
                'avg_length': round(sum(len(word) for word in words) / len(words), 2) if words else 0
            },
            'processing_time': round(processing_time * 1000, 2)
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'分词处理失败: {str(e)}'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({
        'status': 'healthy',
        'timestamp': time.time(),
        'service': 'Chinese Text Segmentation API'
    })

# Vercel需要这个
if __name__ == '__main__':
    app.run()