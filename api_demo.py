import requests
import json
from datetime import datetime
import os

# ===========================
# 1. 配置管理
# ===========================
BASE_URL = "https://jsonplaceholder.typicode.com"  # 改这里就能切换环境
TIMEOUT = 5  # 超时时间（秒）

# ===========================
# 2. 请求封装
# ===========================
def send_request(method, endpoint, data=None, expected_status=200, timeout=TIMEOUT):
    """
    通用的请求发送函数
    相当于把 Postman 的 "Send" 按钮抽象成一个函数
    """
    url = BASE_URL + endpoint
    print(f"[{method}] {url}")

    try:
        if method.upper() == "GET":
            resp = requests.get(url, params=data, timeout=timeout)
        elif method.upper() == "POST":
            resp = requests.post(url, json=data, timeout=timeout)
        else:
            raise ValueError(f"不支持的请求方法: {method}")

        # 自动校验状态码
        assert resp.status_code == expected_status, f"状态码不符, 预期{expected_status}, 实际{resp.status_code}"
        return resp.json()
    except requests.exceptions.Timeout:
        print("❌ 请求超时")
        raise
    except requests.exceptions.ConnectionError:
        print("❌ 网络连接失败")
        raise

# ===========================
# 3. 断言工具
# ===========================
def assert_field_exists(data, field):
    """检查返回数据中是否包含某个字段"""
    assert field in data, f"返回数据中缺少字段: {field}"
    print(f"  ✅ 包含字段: {field}")

def assert_field_value(data, field, expected):
    """检查返回数据的某个字段值是否等于预期"""
    actual = data.get(field)
    assert actual == expected, f"字段 {field} 预期值 {expected}, 实际值 {actual}"
    print(f"  ✅ 字段 {field} 值正确: {expected}")

# ===========================
# 4. 具体测试用例
# ===========================
def test_get_user():
    """测试 GET /posts/1 - 查询帖子"""
    print("\n" + "=" * 40)
    print("测试用例: 查询帖子 GET /posts/1")
    print("=" * 40)

    data = send_request("GET", "/posts/1")
    print(f"返回数据: {json.dumps(data, indent=2, ensure_ascii=False)}")

    # 校验关键字段
    assert_field_exists(data, "id")
    assert_field_exists(data, "title")
    assert_field_exists(data, "body")
    assert_field_value(data, "id", 1)
    print("✅ 测试通过: 查询帖子成功")

def test_create_post():
    """测试 POST /posts - 创建帖子"""
    print("\n" + "=" * 40)
    print("测试用例: 创建帖子 POST /posts")
    print("=" * 40)

    payload = {
        "title": "自动化测试帖子",
        "body": "这是通过自动化脚本创建的帖子",
        "userId": 1
    }
    print(f"请求数据: {json.dumps(payload, indent=2, ensure_ascii=False)}")

    data = send_request("POST", "/posts", data=payload, expected_status=201)
    print(f"返回数据: {json.dumps(data, indent=2, ensure_ascii=False)}")

    assert_field_exists(data, "id")
    assert_field_value(data, "title", payload["title"])
    # 新创建的帖子 id 是 101
    assert_field_value(data, "id", 101)
    print("✅ 测试通过: 创建帖子成功")

def test_create_post_missing_field():
    """测试 POST /posts - 缺少必填字段（异常场景）"""
    print("\n" + "=" * 40)
    print("测试用例: 创建帖子缺少必填字段")
    print("=" * 40)

    payload = {"title": "只有标题"}  # 缺少 body 和 userId
    print(f"请求数据: {json.dumps(payload, indent=2, ensure_ascii=False)}")

    try:
        # jsonplaceholder 比较宽容，这不一定返回 400，这里只是演示异常场景的写法
        data = send_request("POST", "/posts", data=payload, expected_status=201)
        print(f"返回数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
        # 实际项目中这里应该检查错误码
        print("⚠️ 提示: 返回了201，说明服务器允许缺少字段（这是演示，实际场景要对应调整）")
    except AssertionError as e:
        print(f"✅ 测试通过: 服务器返回了预期状态码，断言失败信息: {e}")

# ===========================
# 5. 测试执行入口
# ===========================
if __name__ == "__main__":
    print("=" * 40)
    print(f"接口自动化测试开始 时间: {datetime.now()}")
    print("=" * 40)

    try:
        test_get_user()
        test_create_post()
        test_create_post_missing_field()
    except Exception as e:
        print(f"\n❌ 测试执行失败: {e}")
        exit(1)

    print("\n" + "=" * 40)
    print("所有测试用例执行完成 ✅")
    print("=" * 40)