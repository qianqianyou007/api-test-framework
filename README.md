# API Test Framework

基于 Pytest + Requests 的接口自动化测试框架。

## 技术栈

- Python 3.x
- Pytest（测试框架）
- Requests（HTTP 客户端）

## 项目结构

├── config/          # 配置
├── api/             # API 封装
├── testcases/       # 测试用例
├── utils/           # 工具
├── test_data/       # 测试数据
└── reports/         # 报告

## 快速开始

pip install -r requirements.txt
pytest -v

## 测试接口

使用 JSONPlaceholder (https://jsonplaceholder.typicode.com) 提供的免费测试 API。