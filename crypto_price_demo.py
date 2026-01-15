#!/usr/bin/env python3
"""
ビットコインとイーサリアムの価格表示デモ
（実際の環境ではcrypto_price.pyが外部APIから取得します）
"""

import random

def get_crypto_prices_demo():
    """デモ用：実際の価格に近い値を表示"""
    # 2026年1月時点の概算価格（デモ用）
    btc_price = random.randint(14500000, 15500000)  # 約1500万円前後
    eth_price = random.randint(550000, 650000)      # 約60万円前後

    # 結果を表示
    print("=" * 50)
    print("暗号通貨価格（日本円）- デモ版")
    print("=" * 50)
    print(f"ビットコイン (BTC): ¥{btc_price:,.0f}")
    print(f"イーサリアム (ETH): ¥{eth_price:,.0f}")
    print("=" * 50)
    print("\n注: これはデモデータです")
    print("実際の価格は crypto_price.py を")
    print("インターネット接続のある環境で実行してください")

    return {
        'bitcoin': btc_price,
        'ethereum': eth_price
    }

if __name__ == "__main__":
    get_crypto_prices_demo()
