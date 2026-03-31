
from locust import HttpUser, task, between

class EqualWeightUser(HttpUser):
    wait_time = between(1, 2)
    
    def on_start(self):
        """每个模拟用户开始时执行"""
        pass
    
    @task(1)
    def load_homepage(self):
        """加载首页"""
        self.client.get("/sfsdf")

    @task(1)
    def load_about(self):
        """加载关于页面"""
        self.client.get("/about")

    @task(1)
    def load_contact(self):
        """加载联系页面"""
        self.client.get("/contact")

