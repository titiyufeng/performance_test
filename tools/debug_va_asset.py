#!/usr/bin/env python3
"""
调试脚本 - 测试 CCP 移动端资产查询接口
"""

import requests
import json
from datetime import datetime

def test_asset():
    """
    测试 CCP 移动端资产查询接口
    """
    url = "https://ccp-dev.vscl.net/asset"
    
    params = {
        "currency": "HKD",
        "platform": "iOS",
        "device": "iPhone17,3",
        "userKnownDeviceModel": "iPhone 16",
        "deviceId": "B062A7FB-44D4-4C91-BA15-87AC8D05D7B3",
        "appVer": "2.5.0",
        "osVersion": "26.3.1",
        "screenH": 2556,
        "screenW": 1179,
        "channel": "default",
        "lang": "zh_CN"
    }
    
    headers = {
        "user-agent": "Dart/3.8 (dart:io)",
        "connection": "Keep-Alive",
        "keep-alive": "timeout=5, max=1000",
        "host": "ccp-dev.vscl.net",
        "authorization": "9f0974a32c834c9dbb80a98c9c77d168",
        "content-type": "application/json",
        "account-id": "VA70009"
    }
    
    print(f"\n{'='*60}")
    print(f"请求时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"\n请求 URL: {url}")
    print(f"\n查询参数:")
    for key, value in params.items():
        print(f"  {key}: {value}")
    print(f"\n请求头:")
    for key, value in headers.items():
        print(f"  {key}: {value}")
    print(f"\n{'='*60}")
    print("发送请求...")
    print(f"{'='*60}\n")
    
    try:
        # 发送 GET 请求
        response = requests.get(
            url,
            params=params,
            headers=headers
        )
        
        # 打印响应信息
        print(f"\n{'='*60}")
        print(f"响应状态码: {response.status_code}")
        print(f"响应时间: {response.elapsed.total_seconds():.3f} 秒")
        print(f"{'='*60}")
        print(f"\n响应头:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
        print(f"\n响应体:")
        
        # 尝试解析 JSON 响应
        try:
            response_json = response.json()
            print(json.dumps(response_json, ensure_ascii=False, indent=2))
        except json.JSONDecodeError:
            print(response.text)
        
        print(f"\n{'='*60}\n")
        
        return response
        
    except requests.exceptions.RequestException as e:
        print(f"\n{'='*60}")
        print(f"请求失败: {e}")
        print(f"{'='*60}\n")
        return None


if __name__ == "__main__":
    response = test_asset()
