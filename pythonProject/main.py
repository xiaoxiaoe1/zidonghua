import logging
import pytest
import os

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("开始运行测试用例")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(current_dir)

    # 运行测试
    pytest.main([
        "pytest2.py",
        "-v",
        "--alluredir", "report",
        "--clean-alluredir"
    ])

    logging.info("测试用例运行完成")
    logging.info("Allure 报告已生成在 report 目录中")

    # allure-2.34.0 在项目根目录，从根目录运行 serve 命令
    logging.info("运行以下命令查看报告：")
    logging.info(r'& ".\allure-2.34.0\bin\allure.bat" serve "pythonProject\report"')
