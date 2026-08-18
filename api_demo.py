import requests

# ==================== 1. GET 请求 ====================
print("=" * 40)
print("1. GET 请求示例")
print("=" * 40)

# 带参数的 GET 请求，params 会自动拼接到 URL 后面
url_get = "https://jsonplaceholder.typicode.com/posts/1"   # GET
params = {
    "name": "测试玩家",
    "level": 5,
    "gold": 1000
}

response_get = requests.get(url_get, params=params)

print(f"状态码: {response_get.status_code}")
print(f"返回数据:")
print(response_get.text)  # 打印返回的 JSON 字符串
print()


# ==================== 2. POST 请求 ====================
print("=" * 40)
print("2. POST 请求示例")
print("=" * 40)

# POST 请求，发送 JSON 数据
url_post = "https://jsonplaceholder.typicode.com/posts"    # POST
data = {
    "player_name": "剑神",
    "level": 10,
    "gold": 9999
}

response_post = requests.post(url_post, json=data)

print(f"状态码: {response_post.status_code}")
print(f"返回数据:")
print(response_post.text)
print()


# ==================== 3. 判断结果 ====================
print("=" * 40)
print("3. 断言结果")
print("=" * 40)

if response_get.status_code == 200:
    print("✅ GET 请求成功 (状态码 200)")
else:
    print(f"❌ GET 请求失败 (状态码: {response_get.status_code})")

if response_post.status_code in[200,201]:
    print("✅ POST 请求成功 (状态码 201)")
else:
    print(f"❌ POST 请求失败 (状态码: {response_post.status_code}")

    # 验证返回数据是否包含关键字段
if "id" in response_post.json():
    print(f"✅ POST 返回了 id: {response_post.json()['id']}")
else:
    print("❌ POST 返回中没有 id 字段")

print("\n🎉 脚本执行完毕！")