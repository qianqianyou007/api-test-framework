"""统一的断言工具"""

def assert_status_code(response, expected_code):
    """断言 HTTP 状态码"""
    assert response.status_code == expected_code, \
        f"状态码错误: 期望 {expected_code}，实际 {response.status_code}"

def assert_json_is_list(response):
    """断言响应是 JSON 数组"""
    data = response.json()
    assert isinstance(data, list), f"响应不是列表，实际类型: {type(data)}"

def assert_field_exists(data, field):
    """断言字段存在"""
    assert field in data, f"缺少字段: {field}"

def assert_value_equal(actual, expected, message=""):
    """断言值相等"""
    assert actual == expected, \
        f"{message} 值不匹配: 期望 {expected}，实际 {actual}"