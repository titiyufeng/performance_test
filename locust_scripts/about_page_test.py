from locust import HttpUser, task, between


class AboutPageUser(HttpUser):
    """专门用于测试/about接口的用户类"""
    # 设置等待时间为1-3秒
    wait_time = between(1, 3)
    
    def on_start(self):
        """每个用户开始时执行"""
        # 可以在这里添加初始化逻辑，比如登录等
        pass
    
    @task
    def load_about_page(self):
        """访问/about接口"""
        self.client.get("/about")


# 如果需要添加命令行参数，可以使用以下方式
# from locust import events
# 
# @events.init_command_line_parser.add_listener
# def _(parser):
#     parser.add_argument("--account-id", type=int, default=14098770001, help="Account ID to use for requests")
