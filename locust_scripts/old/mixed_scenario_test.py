from locust import HttpUser, task, between
import time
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

# 账户ID列表
ACCOUNT_IDS = [
    "VA70009", "VA70002", "VA70004", "VA70003"
]

SEC_ACCOUNT_IDS = [
    "S70007", "S70008", "S70009", "S70010"
]

ALL_ACCOUNT_IDS = [
    "S70007", "S70008", "S70009", "S70010", "VA70009", "VA70002", "VA70004", "VA70003"
]
# Cookie 配置
COOKIES = {
    "_c_WBKFRo": "WNYowoDaiZZsj72ykMWVslWIRtsmSXsJZyD6L4yP",
    "_nb_ioWEgULi": "",
    "acw_tc": "2f56e7a517757237803618168ed1f83c2b7b8c9b0a2f4d503f2369fd8e040e",
    "JSESSIONID": "16CB16F0E76F3B553C2594581490E014"
}


class MixedScenarioUser(HttpUser):
    """混合场景测试用户类"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个用户开始时执行"""
        # 为每个用户分配一个账户ID
        self.account_id = random.choice(ACCOUNT_IDS)
        self.sec_account_id = random.choice(SEC_ACCOUNT_IDS)
        self.all_account_id = random.choice(ALL_ACCOUNT_IDS)
        # 设置 Cookie
        self.client.cookies.update(COOKIES)

    @task(5)
    def get_asset(self):
        """查询资产数据"""
        self.client.get(
            "/ccp/asset",
            params={
                "lang": "zh_CN",
                "accountId": self.all_account_id
            },
            headers={
                "authorization": "0b14bd74dfe44adda59fbc54a468edb9"
            },
            name="/ccp/asset"
        )


    @task(4)
    def get_positions(self):
        """查询持仓数据"""
        self.client.get(
            "/ccp/positions",
            params={
                "lang": "zh_CN",
                "accountId": self.sec_account_id,
                "page": 1,
                "limit": 100,
                "segmentIds": "",
                "securityType": ""
            },
            headers={
                "authorization": "0b14bd74dfe44adda59fbc54a468edb9"
            },
            name="/ccp/positions"
        )

    
    @task(1)
    def place_order(self):
        """提交订单"""
        timestamp = int(time.time() * 1000)
        
        # 根据 accountId 首字母设置不同的订单参数
        if self.all_account_id.startswith('V'):
            # 加密货币订单
            contract_id = "00305006428345614336"
            order_type = "LIMIT"
            price = 66599
            quantity = 0.002
        else:
            # 证券订单
            contract_id = "Contract-1612775463841"
            order_type = "ENHANCED_LIMIT"
            price = 1
            quantity = 100
        
        payload = {
            "accountId": self.all_account_id,
            "contractId": contract_id,
            "orderType": order_type,
            "price": price,
            "quantity": quantity,
            "timeInForce": "GTC",
            "onlyRth": True,
            "otc": False,
            "side": "BUY",
            "orderSource": "AGENT",
            "timestamp": timestamp,
            "nonce": f"TXN_{timestamp}",
            "signature": "e9d476a05cba1d9f44f1ede5be25f13d9114260444c965f5bc1d6d9f8e8f56df"
        }
        
        self.client.post(
            "/ccp/order/place",
            params={"lang": "zh_CN"},
            json=payload,
            headers={
                "authorization": "0b14bd74dfe44adda59fbc54a468edb9"
            },
            name="/ccp/order/place"
        )

