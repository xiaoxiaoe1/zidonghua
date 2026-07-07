#基本数据类型包括：数字，浮点，布尔，字符串，元组，列表，字典，集合
# 数据类型 整型，字符型，布尔型, 字符串
# a = 5
# print(type(a))
# b = 3.15
# print(type(b))
# c = True
# print(type(c))
# d = "hello word!"
# print(type(d))
# 强制转化成整型
# e= int(3.14)
# print(e)
# print(type(e))
# 强制转化成浮点型
# f = float(3)
# print(f)
# print(type(f))
# 强制转化成布尔型
# g = bool(0)
# print(g)
# print(type(g))
# 求绝对值
# a = abs(-8)
# print(a)
# 求四舍五入
# b = round(3.49)
# print(b)
# # 访问字符串
# c = "hello, world!"
# print(c)
# print(c[0])
# 求字符串长度
# d = len(c)
# print(d)
#切片左闭右开访问字符串
# print(c[0:5])
# 最后一个求步长
# print(c[0:5:3])
# print(c[6:])
# print(c[-5:-1])
# 反转字符串
# print(c[::-1])
# 字符串函数
# a = "  Hello, World!  "
# 全部小写
# low = a.lower()
# print(low)
# 全部大写
# upp = a.upper()
# print(upp)
# 替换字符串
# rep = a.replace("Hello", "你好")
# print(rep)
# 截取空格打印整型
# str1 = a.strip()
# print(str1)

#基本数据类型包括：数字，浮点，布尔，字符串，元组，列表，字典，集合
#元组只能查询不能修改
# tup = (1, 2, 3, 4, 5, 6, 1, 1)
# print(tup)
# print(tup[0])
# print(tup[0:3])
# 元组统计数量
# cun = tup.count(1)
# print(cun)
# 元组索引
# index = tup.index(4)
# print(index)
# 求元组个数
# a = len(tup)
# print(a)
# 元组排序
# sort = sorted(tup)
# print(sort)
# print(type(sort))

# 列表
# lis = [1, 2, 4, 3, 6, 1]
# print(lis)
# print(lis[0])
# print(lis[1:3])
# 增加列表个数不用赋值
# lis.append(9)
# print(lis)
# lis.insert(2, 8)
# print(lis)
# lis.remove(1)
# print(lis)
# 返回元素位置个数的值
# e = lis.pop(2)
# print(e)
# print(type(lis))

# 从大到小排序
# list = [1, 3, 9, 6, 2, 1]
# list.sort(reverse= True)
# print(list)
# 从小到大排序
# newlist =sorted(list)
# print(newlist)
# 列表排序
# lis.sort()
# print(lis)

# 字符串如何转化成列表?
# a = "hello, world"
# b = ["Hello", "World"]
# 字符串转列表用split函数
# word = a.split(",")
# print(word)
# print(type(word))
# 列表转字符串用join函数
# new =",".join(b)
# print(new)
# print(type(new))

# 字典 特点键值与数据对应
# person = {"name":"xiaoxiaoe", "age":"26", "hex":"fale"}
# key = person.keys()
# print(key)
# value = person.values()
# print(value)
# item = person.items()
# print(item)
# name = person.get("name")
# print(name)
# 移除字典内容
# age = person.pop("age")
# print(age)
# print(person)
# 更新字典
# person1 ={"banji":"6ban"}
# person.update(person1)
# print(person)

# 集合 特点无序性
# fruit = {"apple", "banana", "orgen"}
# print(len(fruit))
# print(fruit)
# fruit.update("huang")
# print(fruit)
# fruit.add("putao")
# print(fruit)
# fruit.remove("putao")
# print(fruit)
# fruit.clear()
# print(fruit)
# print(type(fruit))

# 判断
# x = 8
# if x>0:
#     print(x,"为正数")
# elif x<0:
#     print(x,"为负数")
# else:
#     print("x的值")

# 循环
# nuber = [1, 2, 4, 6, 7]
# for num in nuber:
#     print(num)

# while循环python没有++
# number = 0
# while number<5:
#     number+=1
#     print(number)

# break continue
# number = [1, 2, 4, 5, 6, 7]
# for num in number:
#     if num == 3:
#         break
#     elif num == 6:
#         continue
#     print(num)

# 定义函数
# def add(a,b):
#     return a+b
#
# result = add(10,20)
# print(result)
# ×函数
# def ji(a,b,c,d):
#     return a*b*c*d
#
# reuslt = ji(10, 2000, 3141, 123456)
# print(reuslt)

# 引入函数库
# import os
# dir = os.getcwd()
# print(dir)
# from datetime import datetime
# now = datetime.now()
# print(now)

# 定义一个类 def后面必须要有空格
# class person:
#     def __init__(self, name, age): 定义了一个构造方法，初始化对象属性
#         self.name = name
#         self.age = age
#
#     def greet(self): 定义个方法
#         print(f"Hello, my name is {self.name} and I am {self.age}")
# 定义一个对象并且对象首行不能缩进
# person1 = person("xiaoxiaoe", 20)
# person1.greet()
# person2 = person("dabaicai", 30)
# person2.greet()

# 封装 将数据和方法组合在一块，类可以通过公有和私有的方式来封装数据和方法。
# class person:
#     def __init__(self, name, age):
#         self.name = name #公有成员
#         self.__age = age #私有成员
#
#     def greet(self):
#         print(f"my name is {self.name}.")
#
#     def get_age(self):
#         return self.__age
#     def set_age(self, age):
#         self.__age = age
# person1 = person("xiaoxiaoe", 26)
# person1.greet()
# print(person1.name) #输出xiaoxiaoe直接访问
# # print(person1.__age) #报错，无法直接访问私有成员
#
# # print(person1.get_age()) 输出26
# person1.set_age(40)
# # print(person1.get_age()) 输出40


# 继承是对象之间的关系，一个类可以继承另一个类的方法和属性，继承还可以实现代码的重写
# 坑写子类时要加上(父类)，还有一个要加init
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         print(f"{self.name} is speaking")
#
# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name) #调用父类的构造方法
#         self.breed = breed
#
#     def speak(self):   这里重写了父类的方法
#         print(f"{self.name} is barking")
#
#     def tech(self):   这里增加的父类的方法
#         print(f"{self.name} is teching")
#
# animal = Animal("niuniu")
# animal.speak()
#
# dog = Dog("huainiuniu", "hashiqi")
# dog.speak()
# dog.tech()

# 多态 一种对象的多种形式。有不同对象对同一种消息响应方法也不一样。
# class Animal:
#     def sound(self):
#         pass
#
# class Dog(Animal):
#     def sound(self):
#         print("wolf")
#
# class Cat(Animal):
#     def sound(self):
#         print("miao")
#
# def make_sound(anmial):
#     anmial.sound()
# dog = Dog()
# cat = Cat()
#
# make_sound(dog)
# make_sound(cat)


# 迭代器是一种数据结构，主要访问和遍历，序列，集合[], 字典{},中的元素， 方法有两个__iter__访问本sheng，__next__访问下个元素
# class MyIterator:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.index < len(self.data):
#          curr_index = self.index
#          self.index += 1
#          return self.data[curr_index]
#         else:
#             raise StopIteration
# my_iterator = MyIterator([1, 2, 4, 3, 1])
# for element in my_iterator:
#     print(element)

# 生成器时特殊的迭代器，他是通过遍历或者说时迭代去生成值，不是一次性直接生成 重点时yield语句来定义。 next方法来调取生成器
# def even_rage(start, end):
#     currnt = start
#     while currnt < end:
#         if currnt % 2 == 0:
#             yield currnt
#         currnt += 1
# #  使用生成器产生偶数
# even_nums = even_rage(0, 10)
#
# # 获取生成器的值
# print(next(even_nums))
# print(next(even_nums))
# print(next(even_nums))
# print(next(even_nums))
# print(next(even_nums))

# 装饰器 不修改原有代码的基础上去，给函数增加新的功能
# import time
# def calculate_time(func):
#     def wrapper():
#         start_time = time.time()
#         func() #调用被修饰的函数
#         end_time = time.time()
#         print("运行时间:", end_time - start_time, "秒")
#     return wrapper   # 返回函数对象，而不是调用它
#
# @calculate_time
# def my_functon():
#     time.sleep(1)
# my_functon()

# 推到块一条代码抛出结果
# 求1到10平方的和 集合
# squeres = [x**2 for x in range(1,11)]
# print(squeres)
# 列表的形式无序的输出没有规律
# squeres = {x**2 for x in range(1, 11)}
# print(squeres)
# 字典的形式 字典的特性就是键和值搭配
# squeres = {x: x**2 for x in range(1, 11)}
# print(squeres)

#深浅拷贝
#深拷贝是deepcopy，浅拷贝copy
# 深拷贝就是吧对象完全复制给另一个对象
# 浅拷贝是把对象的引用复制给另一个对象
# import copy
# 原对象
# original_list = [1, 2, [3, 4]]
# 浅拷贝
# shallow_copy = copy.copy(original_list)
# 深拷贝
# deep_copy = copy.deepcopy(original_list)
#修改原对象中的可变对象
# original_list[2].append(5)
# print("原对象:", original_list)
# print("浅拷贝:", shallow_copy)
# print("深拷贝:", deep_copy)

# 多线程编程
# 进程是运行的程序，线程是cpu调度的最小单位，共享资源和变量。一个进程可以包含多个线程，一个线程只能属于一个进程。

# import threading
# # 定义一个函数作为线程的执行任务
# def print_numbers():
#     for i in range(1, 6):
#         print(i)
# # 创建线程对象
# thread1 = threading.Thread(target=print_numbers)
# #
# # 启动线程
# thread1.start()
# #
# # 主线程继续执行其他任务
# for i in range(6, 11):
#     print(i)
# # 等待线程执行完毕
# thread1.join()

