from locust import HttpUser, task, between
import random

# 账户ID列表
ACCOUNT_IDS = [
    "S70009"
]


class TbPositionsUser(HttpUser):
    """TB 移动端持仓查询测试用户类"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个用户开始时执行"""
        # 为每个用户分配一个账户ID
        self.account_id = random.choice(ACCOUNT_IDS)
    
    @task
    def get_tb_positions(self):
        """TB 移动端查询持仓数据"""
        self.client.get(
            "/position/all",
            params={
                "accountId": self.account_id,
                "broker": "VIC",
                "vendor": "Ayers",
                "platform": "iOS",
                "device": "iPhone17,3",
                "userKnownDeviceModel": "iPhone 16",
                "deviceId": "B062A7FB-44D4-4C91-BA15-87AC8D05D7B3",
                "appVer": "2.5.0",
                "osVersion": "26.3.1",
                "screenH": 2556,
                "screenW": 1179,
                "channel": "default",
                "lang": "zh_CN"
            },
            headers={
                "user-agent": "Dart/3.8 (dart:io)",
                "authorization": "9f0974a32c834c9dbb80a98c9c77d168",
                "content-type": "application/json"
            },
            name="/position/all"
        )
