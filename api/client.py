"""封装 HTTP 请求——所有接口调用的唯一入口"""
import requests
from config.config import Config

class ApiClient:
    def __init__(self):
        self.base_url = Config.BASE_URL
        self.timeout = Config.TIMEOUT
        self.headers = Config.HEADERS.copy()

    def get(self, path, params=None, **kwargs):
        """发送 GET 请求"""
        url = f"{self.base_url}{path}"
        response = requests.get(
            url,
            params=params,
            headers=self.headers,
            timeout=self.timeout,
            **kwargs
        )
        return response

    def post(self, path, data=None, **kwargs):
        """发送 POST 请求"""
        url = f"{self.base_url}{path}"
        response = requests.post(
            url,
            json=data,
            headers=self.headers,
            timeout=self.timeout,
            **kwargs
        )
        return response

    def put(self, path, data=None, **kwargs):
        """发送 PUT 请求"""
        url = f"{self.base_url}{path}"
        response = requests.put(
            url,
            json=data,
            headers=self.headers,
            timeout=self.timeout,
            **kwargs
        )
        return response

    def delete(self, path, **kwargs):
        """发送 DELETE 请求"""
        url = f"{self.base_url}{path}"
        response = requests.delete(
            url,
            headers=self.headers,
            timeout=self.timeout,
            **kwargs
        )
        return response