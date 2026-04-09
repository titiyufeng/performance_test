from locust import HttpUser, task, between
import random

# 账号列表
ACCOUNT_IDS = [
    14098770001, 14098770002, 14098770003, 
    14098770004, 14098770005, 14098770006, 
    14098770007, 14098770008, 14098770009
]

class AccountBasedUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个模拟用户开始时分配一个账号"""
        # 为每个用户随机分配一个账号ID
        self.account_id = random.choice(ACCOUNT_IDS)
    
    @task(1)
    def load_homepage(self):
        """3 个账户访问"/"接口"""
        self.client.get("/", params={"accout_id": self.account_id}, name="/")

    # @task(1)
    # def load_about(self):
    #     """3个账户访问"/about"接口"""
    #     self.client.get("/about", params={"accout_id": self.account_id})
    #
    # @task(1)
    # def load_contact(self):
    #     """3个账户访问"/contract"接口"""
    #     self.client.get("/contract", params={"accout_id": self.account_id})
