import requests  # 导入工具箱，相当于“我要用Python发HTTP请求了”

# ============================================================
# 第一部分：发 GET 请求（对应 Postman 里选 GET、填 URL、点 Send）
# ============================================================
print("=" * 40)
print("1. GET 请求示例")
print("=" * 40)

# 这行相当于在 Postman 里输入 URL：https://httpbin.org/get
url_get = "https://httpbin.org/get"

# 这行相当于在 Postman 里 Params 标签下填的键值对
# name=测试玩家, level=5, gold=1000
params = {
    "name": "测试玩家",
    "level": 5,
    "gold": 1000
}

# 这行相当于在 Postman 里点击 Send 按钮
# 把 URL 和参数发出去，服务器返回的结果存到 response_get 里
response_get = requests.get(url_get, params=params)

# 这两行相当于在 Postman 里看返回结果：
# 右上角的状态码（200/404/500...）
print(f"状态码: {response_get.status_code}")
# 下面的大片 JSON 数据
print(f"返回数据:")
print(response_get.text)
print()


# ============================================================
# 第二部分：发 POST 请求（对应 Postman 里选 POST、填 Body JSON、点 Send）
# ============================================================
print("=" * 40)
print("2. POST 请求示例")
print("=" * 40)

# 这行相当于在 Postman 里把方法从 GET 改成 POST
# URL 改成：https://httpbin.org/post
url_post = "https://httpbin.org/post"

# 这行相当于在 Postman 里点 Body → raw → JSON
# 然后在文本框里输入：{"player_name":"剑神","level":10,"gold":9999}
data = {
    "player_name": "剑神",
    "level": 10,
    "gold": 9999
}

# 这行相当于在 Postman 里点 Send
response_post = requests.post(url_post, json=data)

print(f"状态码: {response_post.status_code}")
print(f"返回数据:")
print(response_post.text)
print()


# ============================================================
# 第三部分：自动判断（相当于你肉眼去看状态码是不是 200/201）
# ============================================================
print("=" * 40)
print("3. 断言结果")
print("=" * 40)

# 如果 GET 返回的状态码是 200，说明接口通了
# 相当于你看到 Postman 右上角显示 200
if response_get.status_code == 200:
    print("✅ GET 请求成功 (状态码 200)")
else:
    print(f"❌ GET 请求失败 (状态码: {response_get.status_code})")

# 如果 POST 返回的状态码是 201，说明创建成功了
# 201 = 服务器说"创建成功"，这是 POST 请求标准成功码
if response_post.status_code == 201:
    print("✅ POST 请求成功 (状态码 201)")
else:
    print(f"❌ POST 请求失败 (状态码: {response_post.status_code}")

# 额外验证：POST 返回的数据里有没有 "id" 字段
# 相当于你在 Postman 返回的 JSON 里找有没有 id
if "id" in response_post.json():
    print(f"✅ POST 返回了 id: {response_post.json()['id']}")
else:
    print("❌ POST 返回中没有 id 字段")

print("\n🎉 脚本执行完毕！")