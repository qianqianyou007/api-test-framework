"""框架配置"""

class Config:
    # 基础 URL
    BASE_URL = "https://jsonplaceholder.typicode.com"

    # 超时时间（秒）
    TIMEOUT = 20

    # 默认请求头
    HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }