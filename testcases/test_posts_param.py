"""参数化测试"""
import pytest
from utils.assert_utils import assert_status_code, assert_value_equal


class TestPostsWithParams:
    """参数化测试示例"""

    @pytest.mark.parametrize("post_id", [1, 2, 3, 5, 10])
    def test_post_id_matches(self, client, post_id):
        """测试多篇文章的 ID 匹配"""
        res = client.get(f"/posts/{post_id}")
        assert_status_code(res, 200)
        assert_value_equal(res.json()["id"], post_id)

    @pytest.mark.parametrize("user_id, expected_count", [
        (1, 10),
        (2, 10),
    ])
    def test_filter_by_user(self, client, user_id, expected_count):
        """测试按 userId 过滤"""
        res = client.get("/posts", params={"userId": user_id})
        assert_status_code(res, 200)
        assert len(res.json()) == expected_count

    @pytest.mark.parametrize("invalid_id", [0, -1, 99999])
    def test_invalid_ids(self, client, invalid_id):
        """测试无效 ID"""
        res = client.get(f"/posts/{invalid_id}")
        # id=0 和 id=-1 返回 404 (JSONPlaceholder 特性)
        assert res.status_code in [200, 404], \
            f"意外状态码: {res.status_code}"