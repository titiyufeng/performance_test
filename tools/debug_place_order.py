#!/usr/bin/env python3
"""
调试脚本 - 测试订单提交接口
"""

import requests
import json
import time
import random
from datetime import datetime

def test_place_order():
    """
    测试订单提交接口 (CCP 移动端)
    """
    url = "https://ccp-dev.vscl.net/order/place"
    
    params = {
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
        "trade-token": "00612673560166559744",
        "content-type": "application/json",
        "api-source":"APP"
    }
    
    payload = {
        "contractId": "00305006428345614336",
        "orderType": "LIMIT",
        "side": "BUY",
        "quantity": {
            "value": 1,
            "offset": 3
        },
        "price": {
            "value": 665891,
            "offset": 1
        },
        "stopPrice": None,
        "trailingAmtUnit": None,
        "pegDifferent": None,
        "limitOffset": None,
        "timeInForce": "GTC",
        "onlyRth": False,
        "orderId": None,
        "accountId": "VA70009",
        "timestamp": int(time.time() * 1000),
        "nonce": f"TXN_20260410_{random.randint(1000, 9999)}",
        "signature": "1d2d12ea03e4f365b936512392ea14301693a60ba7615b957d2532db7e7c60c3"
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
    print(f"\n请求体:")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    print(f"\n{'='*60}")
    print("发送请求...")
    print(f"{'='*60}\n")
    
    try:
        # 发送 POST 请求
        response = requests.post(
            url,
            params=params,
            headers=headers,
            json=payload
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
    response = test_place_order()
