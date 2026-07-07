import requests
import json
import time
import logging
import sys
import allure
import pytest
from datetime import datetime


# 强制配置logging到控制台
def setup_logging():
    """配置日志格式和级别"""
    # 清除现有的handlers
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    # 创建formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 创建console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # 配置root logger
    logging.root.setLevel(logging.INFO)
    logging.root.addHandler(console_handler)


# 配置日志
setup_logging()
logger = logging.getLogger(__name__)


class TestValidateInterface:
    """核保验证接口测试类"""

    @allure.step("准备测试数据")
    def prepare_test_data(self):
        """准备测试数据"""
        timestamp = str(int(time.time() * 1000))
        request_id = f"hebaojiaoyanma_{timestamp}"

        payload = {
            "requestId": request_id,
            "c": "WI",
            "data": {
                "productId": "A100000013",
                "outChannelOrderId": "66323958403338552251",
                "effDate": "2020-02-20",
                "applyDate": "2020-12-19",
                "totalPremium": "624.00",
                "isNoticeConfirm": "Y",
                "isShareCoverage": "N",
                "discount": "1",
                "applicant": {
                    "name": "刘建汉",
                    "birthday": "1948-12-07",
                    "sex": "M",
                    "idType": "1",
                    "idno": "51310119881207121X",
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
                        "name": "刘建汉",
                        "birthday": "1988-12-07",
                        "sex": "M",
                        "idType": "1",
                        "idno": "51310119881207121X",
                        "socialSecurity": "Y",
                        "relationshipWithApplicant": "1",
                        "relationshipWithPrimaryInsurant": "1",
                        "contactInfo": {
                            "email": "11123@qq.com"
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
                                "actualPrem": "624.00",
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
                        },
                        "realCheck": True
                    }
                ],
                "serviceAgreementInfo": {
                    "premType": "5"
                },
                "authInfo": {
                    "initialChargeMode": "9"
                },
                "others": {
                    "imgCheckType": "1",
                    "assignEffdate": "Y",
                    "extraInfo": {}
                }
            }
        }

        allure.attach(json.dumps(payload, ensure_ascii=False, indent=2),
                      name="测试数据",
                      attachment_type=allure.attachment_type.JSON)

        return request_id, payload

    @allure.feature("核保验证接口")
    @allure.story("正常流程测试")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("测试核保验证接口 - 正常场景")
    def test_validate_interface(self):
        """
        测试核保验证接口
        """
        # 接口URL
        url = "http://117.72.72.134:8080/gateway/mcp/outChannel/validate?c=WI"

        # 请求头
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        with allure.step("准备测试数据"):
            request_id, payload = self.prepare_test_data()

        try:
            with allure.step("发送请求"):
                # 记录开始时间和请求信息
                start_time = datetime.now()
                logger.info("=" * 60)
                logger.info("开始接口自动化测试")
                logger.info(f"请求URL: {url}")
                logger.info(f"Request ID: {request_id}")

                # 打印请求入参
                logger.info("请求入参:")
                formatted_payload = json.dumps(payload, ensure_ascii=False, indent=2)
                logger.info("\n" + formatted_payload)

                # 在Allure报告中附加请求信息
                allure.attach(url, name="请求URL", attachment_type=allure.attachment_type.TEXT)
                allure.attach(json.dumps(payload, ensure_ascii=False, indent=2),
                              name="请求参数",
                              attachment_type=allure.attachment_type.JSON)
                allure.attach(json.dumps(headers, indent=2),
                              name="请求头",
                              attachment_type=allure.attachment_type.JSON)

                # 发送POST请求
                logger.info("发送POST请求...")
                response = requests.post(
                    url=url,
                    headers=headers,
                    data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                    timeout=30
                )

            with allure.step("处理响应"):
                # 计算请求耗时
                end_time = datetime.now()
                duration = (end_time - start_time).total_seconds()

                # 记录响应信息
                logger.info(f"请求耗时: {duration:.3f}秒")
                logger.info(f"响应状态码: {response.status_code}")

                # 在Allure报告中附加响应信息
                allure.attach(str(response.status_code), name="响应状态码", attachment_type=allure.attachment_type.TEXT)
                allure.attach(str(duration), name="请求耗时(秒)", attachment_type=allure.attachment_type.TEXT)
                allure.attach(json.dumps(dict(response.headers), indent=2),
                              name="响应头",
                              attachment_type=allure.attachment_type.JSON)

                # 尝试解析JSON响应
                try:
                    response_json = response.json()
                    logger.info("响应内容:")
                    formatted_response = json.dumps(response_json, ensure_ascii=False, indent=2)
                    logger.info("\n" + formatted_response)

                    # 在Allure报告中附加响应体
                    allure.attach(json.dumps(response_json, ensure_ascii=False, indent=2),
                                  name="响应体",
                                  attachment_type=allure.attachment_type.JSON)

                    response_data = response_json
                except json.JSONDecodeError:
                    logger.warning("响应内容不是JSON格式")
                    logger.info(f"响应内容: {response.text}")
                    allure.attach(response.text, name="响应体(文本)", attachment_type=allure.attachment_type.TEXT)
                    response_data = response.text

            with allure.step("验证结果"):
                # 检查HTTP状态码
                assert response.status_code == 200, f"HTTP状态码异常: {response.status_code}"

                # 检查响应结构
                if isinstance(response_data, dict):
                    # 验证返回码
                    assert response_data.get("returnCode") == "00", f"业务返回码异常: {response_data.get('returnCode')}"

                    # 验证是否包含data字段
                    assert "data" in response_data, "响应中缺少data字段"

                    # 验证data中是否包含orderId字段
                    data_field = response_data.get("data", {})
                    assert "orderId" in data_field, "响应data中缺少orderId字段"

                    # 记录orderId到报告
                    if "orderId" in data_field:
                        order_id = data_field["orderId"]
                        logger.info(f"响应中包含orderId字段: {order_id}")
                        allure.attach(str(order_id), name="生成的订单ID", attachment_type=allure.attachment_type.TEXT)

                    # 验证returnMsg
                    assert response_data.get(
                        "returnMsg") == "成功", f"业务返回消息异常: {response_data.get('returnMsg')}"

                logger.info("接口测试通过!")
                return True

        except requests.exceptions.Timeout:
            logger.error("请求超时")
            allure.attach("请求超时", name="异常信息", attachment_type=allure.attachment_type.TEXT)
            pytest.fail("请求超时")
        except requests.exceptions.ConnectionError:
            logger.error("连接错误")
            allure.attach("连接错误", name="异常信息", attachment_type=allure.attachment_type.TEXT)
            pytest.fail("连接错误")
        except requests.exceptions.RequestException as e:
            logger.error(f"请求异常: {e}")
            allure.attach(str(e), name="请求异常", attachment_type=allure.attachment_type.TEXT)
            pytest.fail(f"请求异常: {e}")
        except AssertionError as e:
            logger.error(f"断言失败: {e}")
            allure.attach(str(e), name="断言失败", attachment_type=allure.attachment_type.TEXT)
            raise
        except Exception as e:
            logger.error(f"其他异常: {e}")
            allure.attach(str(e), name="其他异常", attachment_type=allure.attachment_type.TEXT)
            pytest.fail(f"其他异常: {e}")


# 保留原有的直接运行功能
if __name__ == "__main__":
    # 直接运行主程序（不使用pytest时）
    logger.info("开始执行接口自动化测试脚本")
    logger.info("=" * 50)

    test_class = TestValidateInterface()
    success = test_class.test_validate_interface()

    logger.info("=" * 50)
    if success:
        logger.info("测试结果: 成功")
    else:
        logger.error("测试结果: 失败")

    sys.exit(0 if success else 1)