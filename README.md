# Locust 性能测试项目

## 项目结构

- locust_scripts/: Locust 脚本目录
- config/: 配置文件目录
- reports/: 测试报告目录
- requirements.txt: 项目依赖
- run_load_test.py: 测试运行脚本

## 脚本说明

1. `basic_load_test.py` - 基础测试脚本
2. `website_test.py` - 网站测试脚本（原始版本）
3. `equal_weight_test.py` - 等权重测试脚本
4. `account_distribution_test.py` - 账号分配测试脚本（按接口分组分配账号）
5. `final_account_test.py` - 最终账号分配测试脚本

## 运行测试

```bash
# 使用账号分配测试脚本（推荐）
python run_load_test.py --host=http://example.com --users=9 --spawn-rate=3 --run-time=5m

# 指定特定的用户类运行
# 运行首页用户测试
locust -f locust_scripts/final_account_test.py HomepageUser

# 运行关于页面用户测试
locust -f locust_scripts/final_account_test.py AboutUser

# 运行合同页面用户测试
locust -f locust_scripts/final_account_test.py ContractUser

# 运行所有用户类测试
locust -f locust_scripts/final_account_test.py
```
## 运行特定测试

### 运行/about接口并发测试（100用户，持续5分钟）
```bash
# 使用统一入口运行
python run_load_test.py --host=http://example.com --users=100 --spawn-rate=20 --run-time=5m

# 或者直接使用Locust命令运行
locust -f locust_scripts/about_page_test.py --host=http://example.com --users=100 --spawn-rate=20 --run-time=5m
```
