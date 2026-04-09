from locust import HttpUser, task, between
import time
import random


# 账户ID列表
ACCOUNT_IDS = [
    "VA70009","VA70002","VA70004","VA70005","S70007","S70008","S70009","S70010"
]

# Cookie 配置
COOKIES = {
    "_c_WBKFRo": "WNYowoDaiZZsj72ykMWVslWIRtsmSXsJZyD6L4yP",
    "_nb_ioWEgULi": "",
    "acw_tc": "2f56e7a517757147388045969e4cb82abaf483a00464fb874b45dc62e60b8a",
    "JSESSIONID": "5FD92A2B5B12DD1F08206E389E95439E"
}


class PlaceOrderUser(HttpUser):
    """测试订单提交接口的用户类"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个用户开始时执行"""
        # 为每个用户分配一个账户ID
        self.account_id = random.choice(ACCOUNT_IDS)
        # 设置 Cookie
        self.client.cookies.update(COOKIES)
    
    @task
    def place_order(self):
        """提交订单"""
        # 生成实时时间戳
        timestamp = int(time.time() * 1000)
        
        # 根据 accountId 首字母设置不同的订单参数
        if self.account_id.startswith('V'):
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
            "accountId": self.account_id,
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
