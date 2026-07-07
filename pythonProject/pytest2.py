# -*- coding: utf-8 -*-
# @Author : 测试小牛
# @Time : 03/09/2023 13:30

'''
# 定义一个 fixture，用于在每个测试用例前后执行的准备工作和清理工作
使用 pytest.fixture 替代 setUp 和 tearDown：
在 pytest 中，使用 fixture 来实现测试用例的前置和后置操作。
setup_and_teardown 是一个 fixture，通过 yield 实现了前置和后置操作。
测试用例函数：
pytest 中的测试用例是普通的函数，函数名以 test_ 开头。
每个测试用例函数中，通过 setup_and_teardown 参数来调用 fixture。'''


import pytest
import requests

# 定义一个 fixture，用于在每个测试用例前后执行的准备工作和清理工作
@pytest.fixture(scope="function")
def setup_and_teardown():
    print("执行用例前执行setUp() method is called.")
    yield
    print("执行用例后执行tearDown() method is called.")

# 测试用例：登录用户1
def test_login_user4(setup_and_teardown):
    username = "user1"
    password = "password1"
    url = "http://117.72.72.134:6000/api/login"
    payload = {
        "username": username,
        "password": password
    }
    response = requests.post(url, json=payload)
    assert response.status_code == 200
    print(username)
    print(password)

# 测试用例：登录用户2
def test_login_user5(setup_and_teardown):
    username = "user2"
    password = "password2"
    url = "http://117.72.72.134:6000/api/login"
    payload = {
        "username": username,
        "password": password
    }
    response = requests.post(url, json=payload)
    assert response.status_code == 200
    print(username)
    print(password)

# 测试用例：登录用户3
def test_login_user6(setup_and_teardown):
    print("333333")
    username = "user3"
    password = "password3"
    url = "http://117.72.72.134:6000/api/login"
    payload = {
        "username": username,
        "password": password
    }
    response = requests.post(url, json=payload)
    assert response.status_code == 200
    print(username)
    print(password)