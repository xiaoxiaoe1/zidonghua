import pymysql  # 导入 PyMySQL 库，用于连接 MySQL 数据库

# 外层 try-except：捕获数据库连接时的错误（如网络问题、认证失败等）
try:
    # 建立数据库连接
    conn = pymysql.connect(
        host='117.72.72.134',   # 数据库服务器 IP 地址
        port=3308,              # 数据库端口号
        user='root',            # 登录用户名
        password='123456',      # 登录密码（生产环境请勿硬编码）
        db='print'              # 要连接的数据库名称（请确保该库存在，或改为实际存在的库名）
    )
    print("连接成功！")

    # 内层 try-except-finally：处理 SQL 执行过程中的错误，并确保资源释放
    try:
        # 创建游标对象
        cursor = conn.cursor()

        # ---------- 1. 准备测试表（先删除旧表，再创建新表） ----------
        cursor.execute('DROP TABLE IF EXISTS student')  # 如果表存在则删除（仅用于测试）
        cursor.execute('''
            CREATE TABLE student (
                id INT PRIMARY KEY AUTO_INCREMENT,   -- 主键，自增
                name VARCHAR(20) NOT NULL,           -- 学生姓名
                age INT                              -- 学生年龄
            )
        ''')
        print("✅ 表 student 创建成功")

        # ---------- 2. 插入数据（增） ----------
        # 使用参数化插入，防止 SQL 注入
        insert_sql = 'INSERT INTO student (name, age) VALUES (%s, %s)'
        cursor.execute(insert_sql, ('张三', 20))
        cursor.execute(insert_sql, ('李四', 22))
        cursor.execute(insert_sql, ('王五', 19))
        print("✅ 插入了 3 条学生记录")

        # ---------- 3. 查询数据（查） ----------
        cursor.execute('SELECT * FROM student')
        rows = cursor.fetchall()
        print("\n📋 当前所有学生记录：")
        for row in rows:
            print(f"  ID: {row[0]}, 姓名: {row[1]}, 年龄: {row[2]}")

        # ---------- 4. 更新数据（改） ----------
        # 将张三的年龄改为 21
        update_sql = 'UPDATE student SET age = %s WHERE name = %s'
        cursor.execute(update_sql, (21, '张三'))
        print("\n✅ 更新了张三的年龄为 21")

        # 再次查询，验证更新结果
        cursor.execute('SELECT * FROM student WHERE name = %s', ('张三',))
        updated_row = cursor.fetchone()
        print(f"📌 更新后张三的信息：ID={updated_row[0]}, 年龄={updated_row[2]}")

        # ---------- 5. 删除数据（删） ----------
        # 删除李四的记录
        delete_sql = 'DELETE FROM student WHERE name = %s'
        cursor.execute(delete_sql, ('李四',))
        print("\n✅ 删除了李四的记录")

        # 再次查询所有，验证删除结果
        cursor.execute('SELECT * FROM student')
        remaining_rows = cursor.fetchall()
        print("\n📋 删除李四后的所有学生记录：")
        for row in remaining_rows:
            print(f"  ID: {row[0]}, 姓名: {row[1]}, 年龄: {row[2]}")

        # ---------- 提交事务 ----------
        conn.commit()
        print("\n🎉 所有操作成功完成，事务已提交")

    except Exception as e:
        # 如果任何 SQL 操作出错，回滚事务，撤销所有更改
        conn.rollback()
        print(f"❌ 操作失败，已回滚事务：{e}")
    finally:
        # 无论是否发生异常，都关闭游标和数据库连接，释放资源
        cursor.close()
        conn.close()
        print("🔒 数据库连接已关闭")

except pymysql.Error as e:
    # 如果连接失败（如服务器不可达、账号密码错误、数据库不存在等），输出错误
    print(f"❌ 连接失败：{e}")
