#!/usr/bin/env python3
"""
调试脚本 - 测试订单提交接口
"""

import requests
import json
import time
from datetime import datetime

def test_place_order():
    """
    测试订单提交接口
    """
    url = "https://bos-dev.vscl.net/ccp/order/place"
    
    params = {
        "lang": "zh_CN"
    }
    
    headers = {
        "authorization": "0b14bd74dfe44adda59fbc54a468edb9",
    }
    
    cookies = {
        "_c_WBKFRo": "WNYowoDaiZZsj72ykMWVslWIRtsmSXsJZyD6L4yP",
        "_nb_ioWEgULi": "",
        "acw_tc": "2f56e7a517757147388045969e4cb82abaf483a00464fb874b45dc62e60b8a",
        "JSESSIONID": "5FD92A2B5B12DD1F08206E389E95439E"
    }
    
    payload = {
        "accountId": "VA70009",
        "contractId": "00305006428345614336",
        "orderType": "LIMIT",
        "price": 66599,
        "quantity": 0.004,
        "timeInForce": "GTC",
        "onlyRth": True,
        "otc": False,
        "side": "BUY",
        "orderSource": "AGENT",
        "timestamp": int(time.time() * 1000),
        "nonce": "TXN_20260409_7QMUOT",
        "signature": "e9d476a05cba1d9f44f1ede5be25f13d9114260444c965f5bc1d6d9f8e8f56df"
    }
    
    print(f"\n{'='*60}")
    print(f"请求时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"\n请求 URL: {url}")
    print(f"请求参数: {json.dumps(params, ensure_ascii=False, indent=2)}")
    print(f"\n请求头:")
    for key, value in headers.items():
        print(f"  {key}: {value}")
    print(f"\nCookies:")
    for key, value in cookies.items():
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
            cookies=cookies,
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
