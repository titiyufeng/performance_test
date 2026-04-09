from locust import HttpUser, task, between
import random

# 合约ID列表
CONTRACT_IDS = [
    "00305006445240270848",
    "00305006415750119424",
    "00305006449447157760",
    "00305006428345614336",
    "Contract-1626355557619",
    "Contract-1612775463836",
    "Contract-1626355584507",
    "Contract-1612775463841"
]


class MarketPriceUser(HttpUser):
    """测试市场行情接口的用户类"""
    wait_time = between(0.5, 2)
    
    def on_start(self):
        """每个用户开始时执行"""
        pass
    
    @task
    def get_market_price(self):
        """获取市场行情数据"""
        contract_id = random.choice(CONTRACT_IDS)
        self.client.get(
            "/marketprice",
            params={
                "lang": "zh_CN",
                "contractIds": contract_id
            },
            headers={
                "authorization": "BU-0b14bd74dfe44adda59fbc54a468edb9"
            },
            name="/marketprice"
        )



