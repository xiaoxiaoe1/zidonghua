
# logging.debug("This is a debug message")DEBUG 级别：最详细的日志级别，用于调试和追踪程序执行的细节。
# logging.info("This is an info message")INFO 级别：用于输出程序运行过程中的一般信息，对程序的运行状态进行监控。
# logging.warning("This is a warning message")WARNING 级别：用于输出警告信息，表示程序可能存在潜在的问题，但不会影响程序的正常执行。
# logging.error("This is an error message")ERROR 级别：用于输出错误信息，表示程序发生了错误，但不影响程序的继续运行。
# logging.critical("This is a critical message")CRITICAL 级别：最高级别的日志，表示程序发生了严重的错误，可能导致程序无法继续运行。
import logging
import requests
import json

# 配置日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 定义请求的URL和报文数据
url = 'http://117.72.72.134:8080/gateway/mcp/outChannel/validate?c=WI'
data = {
    "requestId": "hebaojiaoyanma_3453946894536",
    "c": "WI",
    "data": {
        "productId": "A100000013",
        "outChannelOrderId": "66323958403338552251",
        "effDate": "2020-12-20",
        "applyDate": "2020-12-19",
        "totalPremium": "357.00",
        "isNoticeConfirm": "Y",
        "isShareCoverage": "N",
        "discount": "1",
        "applicant": {
            "name": "士发放",
            "birthday": "1980-01-01",
            "sex": "M",
            "idType": "1",
            "idno": "110101198001010117",
            "contactInfo": {
                "mobile": "16351656161",
                "email": "123@qq.com",
                "contactAddress": {
                    "provinceCode": "110000",
                    "cityCode": "110000",
                    "areaCode": "110101"
                }
            },
            "extend": {
                "taxType": "null",
                "realCheckType": "1"
            }
        },
        "insurants": [
            {
                "seqno": "1",
                "name": "华东师范",
                "birthday": "1998-12-22",
                "sex": "F",
                "idType": "2",
                "idno": "4115190221",
                "socialSecurity": "Y",
                "relationshipWithApplicant": "2",
                "relationshipWithPrimaryInsurant": "1",
                "contactInfo": {
                    "email": "123@qq.com"
                },
                "coverages": [
                    {
                        "planType": "0",
                        "sumInsured": "100000.00",
                        "benLevel": "09",
                        "period": "12",
                        "periodDay": "0",
                        "paymentPeriod": "12",
                        "paymentPeriodDay": "0",
                        "actualPrem": "357.00",
                        "units": ""
                    }
                ],
                "healthNotes": [
                    {
                        "questionId": "P19100001",
                        "answer": "Y",
                        "healthNoteSeq": "1"
                    }
                ],
                "isRenewal": "N",
                "extend": {
                    "realCheckType": "1"
                }
            }
        ],
        "channelInfo": {
            "mainAgentNo": "H2604Z5I3H",
            "sellerCode": "H2604Z5I3H",
            "sellerName": "",
            "independentPromoter": "H2604Z5I1B"
        },
        "serviceAgreementInfo": {
            "premType": "5"
        },
        "authInfo": {
            "initialChargeMode": "9"
        },
        "others": {
            "imgCheckType": "1",
            "assignEffdate": "Y",
            "extraInfo": {

            }
        }
    }
}

# 记录请求开始
logging.info("=== 开始发送HTTP请求 ===")

# 记录请求URL
logging.debug(f"请求URL: {url}")

# 记录请求头
headers = {'Content-Type': 'application/json'}
logging.debug(f"请求头: {headers}")

# 记录请求入参
logging.debug("请求入参:")
logging.debug(json.dumps(data, ensure_ascii=False, indent=2))

# 将字典类型的 data 转换为 JSON 字符串
json_data = json.dumps(data, ensure_ascii=False)
logging.debug(f"JSON序列化后的数据: {json_data}")

try:
    # 发送 POST 请求，获取响应
    logging.info("正在发送POST请求...")
    response = requests.post(url, data=json_data, headers=headers, timeout=30)

    # 记录响应状态
    logging.info(f"请求完成，状态码: {response.status_code}")

    # 记录响应头
    logging.debug(f"响应头: {dict(response.headers)}")

    # 记录返回报文
    logging.debug("返回报文:")
    try:
        # 尝试解析JSON响应
        response_json = response.json()
        logging.debug(json.dumps(response_json, ensure_ascii=False, indent=2))
    except json.JSONDecodeError:
        # 如果不是JSON格式，直接记录文本
        logging.debug(response.text)

    # 输出响应的内容到控制台
    print("\n" + "=" * 50)
    print("响应内容:")
    print("=" * 50)
    print(response.text)

    # 记录请求耗时等信息
    logging.info(f"请求耗时: {response.elapsed.total_seconds():.2f}秒")

except requests.exceptions.Timeout:
    logging.error("请求超时")
except requests.exceptions.ConnectionError:
    logging.error("连接错误，请检查网络或URL")
except requests.exceptions.RequestException as e:
    logging.error(f"请求异常: {e}")
except Exception as e:
    logging.error(f"未知错误: {e}")

logging.info("=== 请求处理完成 ===")











