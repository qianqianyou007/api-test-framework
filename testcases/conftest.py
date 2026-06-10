"""测试用例的全局 fixture"""
import pytest
import sys
import os

# 把项目根目录加到 sys.path，这样能 import api 和 utils
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.client import ApiClient

@pytest.fixture(scope="session")
def client():
    """提供全局 API 客户端实例"""
    return ApiClient()

@pytest.fixture
def sample_post_data():
    """提供测试用的文章数据"""
    return {"title": "测试文章", "body": "这是内容", "userId": 1}