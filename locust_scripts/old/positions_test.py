from locust import HttpUser, task, between
import random

# 账户ID列表
ACCOUNT_IDS = [
    "S70007","S70008","S70009","S70010"
]

# Cookie 配置
COOKIES = {
    "_c_WBKFRo": "WNYowoDaiZZsj72ykMWVslWIRtsmSXsJZyD6L4yP",
    "_nb_ioWEgULi": "",
    "acw_tc": "2f56e7a517757237803618168ed1f83c2b7b8c9b0a2f4d503f2369fd8e040e",
    "JSESSIONID": "16CB16F0E76F3B553C2594581490E014"
}


class PositionsUser(HttpUser):
    """测试持仓查询接口的用户类"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个用户开始时执行"""
        # 为每个用户分配一个账户ID
        self.account_id = random.choice(ACCOUNT_IDS)
        # 设置 Cookie
        self.client.cookies.update(COOKIES)
    
    @task
    def get_positions(self):
        """查询持仓数据"""
        self.client.get(
            "/ccp/positions",
            params={
                "lang": "zh_CN",
                "accountId": self.account_id,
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
