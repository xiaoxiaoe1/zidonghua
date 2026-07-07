import openpyxl
import os
def read_excel_value(file_path, row, column):
    # 打开Excel文件
    workbook = openpyxl.load_workbook(file_path)

    # 选择第一个工作表（如果有多个工作表的话）
    worksheet = workbook.active

    # 读取指定行和列的值
    value = worksheet.cell(row=row, column=column).value

    return value

# 获取当前脚本所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 构建相对路径
file_path = os.path.join(current_dir, "case", "A1000013.xlsx")

value1 = read_excel_value(file_path, 2, 2)
value2 = read_excel_value(file_path, 3, 2)

print(value1)
print(value2)
