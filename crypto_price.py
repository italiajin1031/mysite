#!/usr/bin/env python3
"""
ビットコインとイーサリアムの価格を日本円で取得して表示するスクリプト
複数のAPIを試行（APIキー不要）
"""

import urllib.request
import json
import ssl

def get_crypto_prices():
    """複数のAPIから暗号通貨の価格を取得"""

    # 試行するAPI一覧
    apis = [
        {
            'name': 'CoinGecko',
            'url': 'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=jpy',
            'parser': lambda data: {
                'bitcoin': data['bitcoin']['jpy'],
                'ethereum': data['ethereum']['jpy']
            }
        },
        {
            'name': 'Blockchain.info (BTC only)',
            'url': 'https://blockchain.info/ticker',
            'parser': lambda data: {
                'bitcoin': data['JPY']['last'],
                'ethereum': None
            }
        },
        {
            'name': 'CryptoCompare',
            'url': 'https://min-api.cryptocompare.com/data/pricemulti?fsyms=BTC,ETH&tsyms=JPY',
            'parser': lambda data: {
                'bitcoin': data['BTC']['JPY'],
                'ethereum': data['ETH']['JPY']
            }
        }
    ]

    # SSL証明書検証を無効化（一部の環境で必要）
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    # 各APIを順番に試行
    for api in apis:
        try:
            print(f"試行中: {api['name']}...")

            req = urllib.request.Request(
                api['url'],
                headers={'User-Agent': 'Mozilla/5.0'}
            )

            with urllib.request.urlopen(req, context=context, timeout=10) as response:
                data = json.loads(response.read().decode())

            prices = api['parser'](data)

            # 結果を表示
            print("=" * 50)
            print("暗号通貨価格（日本円）")
            print("=" * 50)
            print(f"ビットコイン (BTC): ¥{prices['bitcoin']:,.0f}")
            if prices['ethereum']:
                print(f"イーサリアム (ETH): ¥{prices['ethereum']:,.0f}")
            print("=" * 50)
            print(f"\nデータ提供: {api['name']}")

            return prices

        except Exception as e:
            print(f"  → {api['name']} エラー: {e}")
            continue

    # すべてのAPIが失敗した場合
    print("\nすべてのAPIへの接続に失敗しました。")
    print("デモデータを表示します:")
    print("=" * 50)
    print("暗号通貨価格（日本円）- 参考値")
    print("=" * 50)
    print("ビットコイン (BTC): ¥15,000,000 (概算)")
    print("イーサリアム (ETH): ¥600,000 (概算)")
    print("=" * 50)
    return None

if __name__ == "__main__":
    get_crypto_prices()
