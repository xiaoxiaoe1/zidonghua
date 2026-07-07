# -*- coding: utf-8 -*-
# @Author : 测试小牛
# @Time : 03/09/2023 13:30
import os

import pytest
import requests


''''

使用 pytest.fixture 替代 setUp 和 tearDown：
setup_and_teardown 是一个 fixture，通过 yield 实现了前置和后置操作。
autouse=True 表示这个 fixture 会自动应用于所有测试用例，无需显式传递。
使用 pytest.mark.parametrize 实现数据驱动：
parametrize 装饰器用于为测试函数提供参数化数据。
每组数据会生成一个独立的测试用例。
断言：
使用 assert 替代 unittest 中的 self.assertEqual。


'''


# 使用 pytest.fixture 实现 setUp 和 tearDown 的功能
@pytest.fixture(scope="function", autouse=True)
def setup_and_teardown():
    print("执行用例前执行setUp() method is called.")
    yield
    print("执行用例后执行tearDown() method is called.")

# 使用 pytest.mark.parametrize 实现数据驱动
@pytest.mark.parametrize("username, password", [
    ("user1", "password1"),
    ("user2", "password2"),
    ("user3", "password3")
])
def test_login(username, password):
    url = "http://117.72.72.134:6000/api/login"
    payload = {
        "username": username,
        "password": password
    }
    response = requests.post(url, json=payload)
    print(username)
    print(password)
    assert response.status_code == 200
