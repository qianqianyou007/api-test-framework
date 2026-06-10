"""测试 JSONPlaceholder /posts 接口"""
from utils.assert_utils import (
    assert_status_code,
    assert_json_is_list,
    assert_field_exists,
    assert_value_equal
)


class TestGetPosts:
    """GET /posts 测试"""

    def test_get_all_posts_returns_200(self, client):
        """获取所有文章应返回 200"""
        res = client.get("/posts")
        assert_status_code(res, 200)

    def test_get_all_posts_returns_list(self, client):
        """获取所有文章应返回列表"""
        res = client.get("/posts")
        assert_json_is_list(res)

    def test_get_all_posts_returns_100(self, client):
        """获取所有文章应返回 100 条"""
        res = client.get("/posts")
        assert len(res.json()) == 100

    def test_first_post_has_required_fields(self, client):
        """第一篇文章应包含 id, title, body, userId"""
        res = client.get("/posts/1")
        data = res.json()
        for field in ["id", "title", "body", "userId"]:
            assert_field_exists(data, field)

    def test_get_post_by_id(self, client):
        """根据 ID 获取文章"""
        res = client.get("/posts/1")
        assert_status_code(res, 200)
        assert_value_equal(res.json()["id"], 1)

    def test_get_nonexistent_post(self, client):
        """获取不存在的文章应返回 404"""
        res = client.get("/posts/99999")
        assert_status_code(res, 404)


class TestCreatePost:
    """POST /posts 测试"""

    def test_create_post_returns_201(self, client, sample_post_data):
        """创建文章应返回 201"""
        res = client.post("/posts", data=sample_post_data)
        assert_status_code(res, 201)

    def test_create_post_returns_id(self, client, sample_post_data):
        """创建文章应返回 id"""
        res = client.post("/posts", data=sample_post_data)
        assert_field_exists(res.json(), "id")

    def test_create_post_preserves_title(self, client, sample_post_data):
        """创建的文章标题应与发送的一致"""
        res = client.post("/posts", data=sample_post_data)
        assert_value_equal(
            res.json()["title"],
            sample_post_data["title"],
            "title"
        )


class TestUpdatePost:
    """PUT /posts 测试"""

    def test_update_post_returns_200(self, client):
        """更新文章应返回 200"""
        updated = {"id": 1, "title": "新标题", "body": "新内容", "userId": 1}
        res = client.put("/posts/1", data=updated)
        assert_status_code(res, 200)

    def test_update_post_title_changes(self, client):
        """更新后标题应变更"""
        updated = {"id": 1, "title": "修改后的标题", "body": "新内容", "userId": 1}
        res = client.put("/posts/1", data=updated)
        assert_value_equal(res.json()["title"], "修改后的标题")


class TestDeletePost:
    """DELETE /posts 测试"""

    def test_delete_post_returns_200(self, client):
        """删除文章应返回 200"""
        res = client.delete("/posts/1")
        assert_status_code(res, 200)