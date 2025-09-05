# Chat Assistant Python

一个基于Python的聊天助手项目。

## 项目简介

这是一个基于Dify AI的聊天助手API服务，使用Python和FastAPI开发，提供RESTful API接口进行对话交互。

## 功能特性

- 🤖 基于Dify AI的智能对话
- 🚀 使用 FastApi搭建路由
- 🌍 CORS跨域支持

## 技术栈

- Python 3.8+
- FastAPI - 现代高性能Web框架
- Uvicorn - ASGI服务器
- Requests - HTTP请求库
- Pydantic - 数据验证
- Dify AI API - AI对话引擎
=======
=======

## 安装说明

### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 安装步骤

1. 克隆项目到本地：
```bash
git clone <repository-url>
cd chat-assistant-py
```

2. 创建虚拟环境（推荐）：
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```
=======
=======

## 使用方法

1. 运行API服务：
```bash
python main.py
```

或者使用uvicorn直接运行：
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

2. API服务将在 `http://127.0.0.1:8000` 启动

3. 访问API文档：`http://127.0.0.1:8000/docs`

## 项目结构

```
chat-assistant-py/
├── README.md          # 项目说明文档
├── main.py           # FastAPI应用主程序
└── requirements.txt   # 依赖包列表
```