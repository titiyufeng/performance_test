#!/usr/bin/env python3
"""
TB 移动端持仓查询接口性能测试启动脚本
"""

import os
import argparse
from config.settings import TARGET_URL, USERS, SPAWN_RATE, RUN_TIME, REPORT_PATH

def run_load_test(host=None, users=None, spawn_rate=None, run_time=None, headless=False):
    """
    运行 Locust 性能测试
    
    Args:
        host: 目标主机地址
        users: 用户数
        spawn_rate: 每秒新增用户数
        run_time: 运行时间
        headless: 是否以无头模式运行
    """
    # 使用默认值或传入的参数
    host = host or TARGET_URL
    users = users or USERS
    spawn_rate = spawn_rate or SPAWN_RATE
    run_time = run_time or RUN_TIME
    
    # 构建命令
    cmd = f"locust -f ../locust_scripts/vic/tb_positions_test.py --host={host} --users={users} --spawn-rate={spawn_rate} --run-time={run_time}"
    
    if headless:
        cmd += " --headless"
        
    cmd += f" --html={REPORT_PATH}"
    
    print(f"运行命令: {cmd}")
    os.system(cmd)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="运行 TB 移动端持仓查询接口性能测试")
    parser.add_argument("--host", help="目标主机地址，例如：https://tb-dev.vscl.net")
    parser.add_argument("--users", type=int, help="用户数")
    parser.add_argument("--spawn-rate", type=int, help="每秒新增用户数")
    parser.add_argument("--run-time", help="运行时间 (e.g., 10s, 5m, 1h)")
    parser.add_argument("--headless", action="store_true", help="以无头模式运行")
    
    args = parser.parse_args()
    
    run_load_test(
        host=args.host,
        users=args.users,
        spawn_rate=args.spawn_rate,
        run_time=args.run_time,
        headless=args.headless
    )
