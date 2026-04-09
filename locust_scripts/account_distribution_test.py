from locust import HttpUser, task, between
import random

# 账号列表按接口分组
ACCOUNT_GROUPS = {
    "homepage": [14098770001, 14098770002, 14098770003],
    "about": [14098770004, 14098770005, 14098770006],
    "contract": [14098770007, 14098770008, 14098770009]
}

class HomepageUser(HttpUser):
    """访问首页的用户组"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """为用户分配账号"""
        self.account_id = random.choice(ACCOUNT_GROUPS["homepage"])
    
    @task
    def load_homepage(self):
        """访问"/"接口"""
        self.client.get("/", params={"accout_id": self.account_id}, name="/")


class AboutUser(HttpUser):
    """访问关于页面的用户组"""
    wait_time = between(1, 3)
    
    def on_start(self):
        """为用户分配账号"""
        self.account_id = random.choice(ACCOUNT_GROUPS["about"])
    @task
    def load_about(self):
        """访问"/about"接口"""
        self.client.get("/about", params={"accout_id": self.account_id}, name="/about")


class ContractUser(HttpUser):
    """访问合同页面的用户组"""
    wait_time = between(1, 3)

    def on_start(self):
        """为用户分配账号"""
        self.account_id = random.choice(ACCOUNT_GROUPS["contract"])
    
    @task
    def load_contract(self):
        """访问"/contract"接口"""
        self.client.get("/contract", params={"accout_id": self.account_id}, name="/contract")
