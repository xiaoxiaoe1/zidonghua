#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import logging
import openpyxl  #excel框架
import os
from datetime import datetime

# ==================== 日志配置（控制台 + 文件） ====================
logger = logging.getLogger()
logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console_handler.setFormatter(console_format)
logger.addHandler(console_handler)

file_handler = logging.FileHandler('app.log', mode='a', encoding='utf-8')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(console_format)
logger.addHandler(file_handler)


# ==================== Excel 读取函数 ====================
def read_excel_cases(file_path, sheet_name=0):
    """
    从 Excel 读取测试用例，返回列表，每个元素为字典（key为列名，value为单元格值）
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Excel 文件不存在：{file_path}")

    workbook = openpyxl.load_workbook(file_path, data_only=True)
    # 如果 sheet_name 是数字则按索引取，否则按名称取
    if isinstance(sheet_name, int):
        worksheet = workbook.worksheets[sheet_name]
    else:
        worksheet = workbook[sheet_name]

    # 获取表头（第一行）
    headers = []
    for col in range(1, worksheet.max_column + 1):
        cell_value = worksheet.cell(row=1, column=col).value
        headers.append(cell_value)

    cases = []
    # 从第二行开始读取数据
    for row in range(2, worksheet.max_row + 1):
        row_data = {}
        for col_idx, header in enumerate(headers, start=1):
            value = worksheet.cell(row=row, column=col_idx).value
            row_data[header] = value
        # 跳过全空行
        if any(v is not None for v in row_data.values()):
            cases.append(row_data)
    workbook.close()
    return cases


# ==================== 接口请求函数 ====================
def send_premium_request(base_url, case_data):
    """
    根据单个用例数据发送保费试算请求，返回响应对象
    """
    # 构建请求体（固定字段 + 动态参数）
    data = {
        "data": {
            "applyDate": case_data.get("applyDate", "2021-07-16"),
            "insurants": [
                {
                    "birthday": case_data.get("birthday", "2000-12-22"),
                    "coverages": [
                        {
                            "benLevel": "09",
                            "period": "12",
                            "periodDay": "0",
                            "sumInsured": int(case_data.get("sumInsured", 1000))
                        }
                    ],
                    "hasSocialSecurity": str(case_data.get("hasSocialSecurity", "true")).lower(),
                    "isRenewal": "N",
                    "relationshipWithPrimaryInsurant": "1",
                    "seqno": "1",
                    "sex": case_data.get("sex", "M")
                }
            ],
            "isShareCoverage": "N",
            "premType": "1",
            "productId": case_data.get("productId", "A100000013")
        }
    }
    json_data = json.dumps(data)
    headers = {'Content-Type': 'application/json'}

    response = requests.post(base_url, data=json_data, headers=headers, timeout=10)
    return response, data


# ==================== 主程序 ====================
if __name__ == "__main__":
    # -------- 配置 --------
    BASE_URL = "http://117.72.72.134:8080/gateway/mcp/outChannel/calculatePremium?c=WI"
    EXCEL_PATH = r'E:\D\claude\test\pythonProject\case\A1000013.xlsx'  # 请修改为实际Excel路径
    SHEET_NAME = 0  # 或使用工作表名称，如 'Sheet1'

    logging.info("=" * 60)
    logging.info("开始自动化接口测试（从Excel读取用例）")

    try:
        # 1. 读取Excel用例
        logging.info(f"正在读取Excel文件：{EXCEL_PATH}")
        cases = read_excel_cases(EXCEL_PATH, SHEET_NAME)
        logging.info(f"共读取到 {len(cases)} 个测试用例")

        # 2. 循环发送请求
        for idx, case in enumerate(cases, start=1):
            logging.info("-" * 40)
            logging.info(f"执行用例 #{idx}：{case}")

            try:
                resp, request_data = send_premium_request(BASE_URL, case)
                # 根据状态码选择日志级别
                if resp.status_code >= 400:
                    log_func = logging.error
                else:
                    log_func = logging.info

                log_func(f"用例 #{idx} 响应状态码：{resp.status_code}")
                log_func(f"用例 #{idx} 响应内容：{resp.text}")
                # 尝试解析JSON
                try:
                    resp_json = resp.json()
                    log_func(f"用例 #{idx} 响应JSON：{json.dumps(resp_json, ensure_ascii=False, indent=2)}")
                except ValueError:
                    logging.warning(f"用例 #{idx} 响应不是合法JSON格式")
            except requests.exceptions.Timeout:
                logging.error(f"用例 #{idx} 请求超时")
            except requests.exceptions.RequestException as e:
                logging.error(f"用例 #{idx} 请求异常：{e}")
            except Exception as e:
                logging.error(f"用例 #{idx} 未知异常：{e}")

    except FileNotFoundError as e:
        logging.error(f"Excel读取失败：{e}")
        # 列出目录内容帮助排查
        dir_path = os.path.dirname(EXCEL_PATH)
        if os.path.exists(dir_path):
            logging.info(f"目录 {dir_path} 中的文件：")
            for f in os.listdir(dir_path):
                logging.info(f"  {f}")
        else:
            logging.error(f"目录 {dir_path} 不存在")
    except Exception as e:
        logging.error(f"程序执行过程中发生异常：{e}")
    finally:
        logging.info("=" * 60)
        logging.info("自动化测试结束")