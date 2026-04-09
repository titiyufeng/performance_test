# Locust 性能测试项目

基于 Locust 的性能测试框架，用于对交易系统进行压力测试。

## 项目结构

```
performance_test/
├── config/                    # 配置文件目录
│   ├── settings.py            # 全局配置
│   └── about_settings.py      # About 页面测试配置
├── locust_scripts/            # Locust 测试脚本目录
│   ├── vic/                   # 主测试脚本集
│   │   ├── asset_test.py      # 资产查询接口测试
│   │   ├── market_price_test.py  # 市场行情查询测试
│   │   ├── place_order_test.py   # 订单提交测试
│   │   ├── positions_test.py     # 持仓查询测试
│   │   └── mixed_scenario_test.py # 混合场景测试（推荐）
│   ├── about_page_test.py
│   ├── account_based_test.py
│   ├── account_distribution_test.py
│   └── equal_weight_test.py
├── run/                       # 执行脚本目录
│   ├── run_asset_test.py
│   ├── run_market_price_test.py
│   ├── run_place_order_test.py
│   ├── run_positions_test.py
│   └── run_mixed_scenario_test.py  # 混合场景执行脚本（推荐）
├── reports/                   # 测试报告目录
│   └── report.html            # 最新测试报告
├── tools/                     # 调试工具目录
│   ├── debug_place_order.py   # 订单提交接口调试
│   └── debug_market_price.py  # 市场行情接口调试
├── requirements.txt           # 项目依赖
└── README.md                  # 项目说明文档
```

## 测试场景说明

### 1. 资产查询测试 (`asset_test.py`)
- **接口**: `GET /ccp/asset`
- **功能**: 查询用户资产数据
- **参数**: accountId（随机选择）
- **账户**: S70007, S70008, S70009, S70010, VA70009, VA70002, VA70004, VA70005

### 2. 市场行情查询测试 (`market_price_test.py`)
- **接口**: `GET /marketprice`
- **功能**: 查询合约行情数据
- **参数**: contractIds（随机选择8个合约之一）
- **认证**: BU- 前缀 token

### 3. 订单提交测试 (`place_order_test.py`)
- **接口**: `POST /ccp/order/place`
- **功能**: 提交交易订单
- **参数**: 根据 accountId 首字母自动选择参数
  - **V 开头（加密货币）**: contractId="00305006428345614336", orderType="LIMIT", price=66599, quantity=0.002
  - **S 开头（证券）**: contractId="Contract-1612775463841", orderType="ENHANCED_LIMIT", price=1, quantity=100
- **账户**: S70007, S70008, S70009, S70010, VA70009, VA70002, VA70004, VA70005

### 4. 持仓查询测试 (`positions_test.py`)
- **接口**: `GET /ccp/positions`
- **功能**: 查询用户持仓数据
- **参数**: accountId（随机选择）, page=1, limit=100
- **账户**: S70007, S70008, S70009, S70010

### 5. 混合场景测试 (`mixed_scenario_test.py`) ⭐ 推荐
- **功能**: 模拟真实用户行为，混合多个接口请求
- **包含接口**:
  - 资产查询 - 权重 5 (50%)
  - 持仓查询 - 权重 4 (40%)
  - 订单提交 - 权重 1 (10%)
- **特点**: 根据账户类型自动适配订单参数

## 环境配置

### 安装依赖
```bash
pip install -r requirements.txt
```

### 配置文件
在 `config/settings.py` 中修改默认配置：
```python
TARGET_URL = "https://bos-dev.vscl.net"  # 目标服务器
USERS = 10          # 默认用户数
SPAWN_RATE = 2      # 每秒新增用户数
RUN_TIME = "5m"     # 运行时间
```

## 运行测试

### 方式一：使用执行脚本（推荐）

```bash
# 混合场景测试（推荐）
python run/run_mixed_scenario_test.py --host=https://bos-dev.vscl.net --users=50 --spawn-rate=10 --run-time=5m --headless

# 资产查询测试
python run/run_asset_test.py --host=https://bos-dev.vscl.net --users=50 --spawn-rate=10 --run-time=5m --headless

# 市场行情查询测试
python run/run_market_price_test.py --host=https://bos-dev.vscl.net --users=50 --spawn-rate=10 --run-time=5m --headless

# 订单提交测试
python run/run_place_order_test.py --host=https://bos-dev.vscl.net --users=50 --spawn-rate=10 --run-time=5m --headless

# 持仓查询测试
python run/run_positions_test.py --host=https://bos-dev.vscl.net --users=50 --spawn-rate=10 --run-time=5m --headless
```

### 方式二：使用 Web UI

不带 `--headless` 参数启动，然后在浏览器中访问 `http://localhost:8089`：

```bash
python run/run_mixed_scenario_test.py --host=https://bos-dev.vscl.net
```

## 命令行参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--host` | 目标服务器地址 | `https://bos-dev.vscl.net` |
| `--users` | 并发用户数 | `50` |
| `--spawn-rate` | 每秒新增用户数 | `10` |
| `--run-time` | 运行时间 | `5m`, `1h`, `30s` |
| `--headless` | 无头模式（不启动 Web UI） | `--headless` |

## 测试报告

测试完成后，HTML 报告会自动生成在 `reports/report.html` 中，可以用浏览器打开查看详细统计信息。

## 调试工具

在 `tools/` 目录下提供了接口调试脚本：

```bash
# 调试订单提交接口
python tools/debug_place_order.py

# 调试市场行情接口
python tools/debug_market_price.py
```

## 注意事项

1. **订单提交是写操作**，请在测试环境使用，避免影响生产数据
2. **签名验证**：订单提交接口需要签名验证，当前使用示例签名，如需动态签名需根据实际算法实现
3. **Cookie 配置**：测试脚本中的 Cookie 可能需要定期更新
4. **并发控制**：建议从小用户数开始逐步增加，观察系统响应
5. **统计聚合**：所有请求都使用 `name` 参数确保统计数据正确聚合，不会因查询参数不同而分组
