#!/usr/bin/env python3
"""
调试脚本 - 测试市场行情接口
"""

import requests
import json
from datetime import datetime

def test_market_price():
    """
    测试市场行情接口
    """
    url = "https://quotes-dev.vscl.net/marketprice"
    params = {
        "lang": "zh_CN",
        "contractIds": "00305006428345614336"
    }
    headers = {
        "authorization": "BU-0b14bd74dfe44adda59fbc54a468edb9",
    }
    
    print(f"\n{'='*60}")
    print(f"请求时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"\n请求 URL: {url}")
    print(f"请求参数: {json.dumps(params, ensure_ascii=False, indent=2)}")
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
    response = test_market_price()
