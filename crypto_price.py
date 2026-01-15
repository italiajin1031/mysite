#!/usr/bin/env python3
"""
ビットコインとイーサリアムの価格を日本円で取得して表示するスクリプト
CoinGecko APIを使用（APIキー不要）
"""

import urllib.request
import json

def get_crypto_prices():
    """CoinGecko APIから暗号通貨の価格を取得"""
    # CoinGecko API（無料、APIキー不要）
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=jpy"

    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())

        # ビットコインの価格
        btc_price = data['bitcoin']['jpy']
        # イーサリアムの価格
        eth_price = data['ethereum']['jpy']

        # 結果を表示
        print("=" * 50)
        print("暗号通貨価格（日本円）")
        print("=" * 50)
        print(f"ビットコイン (BTC): ¥{btc_price:,.0f}")
        print(f"イーサリアム (ETH): ¥{eth_price:,.0f}")
        print("=" * 50)
        print("\nデータ提供: CoinGecko API")

        return {
            'bitcoin': btc_price,
            'ethereum': eth_price
        }

    except Exception as e:
        print(f"エラーが発生しました: {e}")
        return None

if __name__ == "__main__":
    get_crypto_prices()
