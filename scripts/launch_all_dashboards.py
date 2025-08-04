#!/usr/bin/env python3
"""
すべてのカテゴリ別ダッシュボードを同時起動するランチャースクリプト
各ダッシュボードは異なるポートで起動し、複数のブラウザタブで同時に閲覧可能
"""

import subprocess
import threading
import time
import webbrowser
import yaml
from pathlib import Path

def load_config():
    """YAML設定ファイルを読み込み"""
    config_path = Path(__file__).parent.parent / "config" / "dashboard_config.yaml"
    try:
        with open(config_path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
        return config
    except FileNotFoundError:
        print(f"❌ 設定ファイルが見つかりません: {config_path}")
        raise
    except yaml.YAMLError as e:
        print(f"❌ YAML設定ファイルの読み込みエラー: {e}")
        raise

# 設定を読み込み
CONFIG = load_config()
DASHBOARDS = [
    {
        "name": dashboard_config["name"],
        "file": dashboard_config["file"],
        "port": dashboard_config["port"],
        "url": dashboard_config["url"]
    }
    for dashboard_config in CONFIG["dashboards"].values()
]

def run_dashboard(dashboard):
    """個別のダッシュボードを実行"""
    try:
        print(f"🚀 {dashboard['name']} ダッシュボードを起動中... (ポート: {dashboard['port']})")
        dashboard_dir = Path(__file__).parent.parent / "dashboards"
        subprocess.run(["python", dashboard_dir / dashboard["file"]], 
                      cwd=Path(__file__).parent.parent, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ {dashboard['name']} ダッシュボードの起動に失敗: {e}")
    except KeyboardInterrupt:
        print(f"🛑 {dashboard['name']} ダッシュボードを停止します")

def open_browsers():
    """すべてのダッシュボードをブラウザで開く"""
    print("🌐 ブラウザでダッシュボードを開いています...")
    browser_delay = CONFIG.get("settings", {}).get("browser_open_delay", 5)
    print(f"各ダッシュボードの起動を待っています（{browser_delay}秒後に開始）...")
    time.sleep(browser_delay)
    
    for dashboard in DASHBOARDS:
        try:
            print(f"📂 {dashboard['name']}: {dashboard['url']}")
            webbrowser.open_new_tab(dashboard["url"])
            time.sleep(0.5)  # ブラウザの負荷を軽減
        except Exception as e:
            print(f"❌ {dashboard['name']} のブラウザ起動に失敗: {e}")

def main():
    """メイン処理"""
    print("="*80)
    print("🎯 HLE カテゴリ別ダッシュボード一括起動ツール")
    print("="*80)
    
    print("📋 起動するダッシュボード:")
    for i, dashboard in enumerate(DASHBOARDS, 1):
        print(f"  {i}. {dashboard['name']} - {dashboard['url']}")
    
    print("\n⚠️  注意事項:")
    print("  - 各ダッシュボードは異なるポートで起動されます")
    print("  - ブラウザで複数タブが開かれます")
    print("  - 全て停止するには Ctrl+C を押してください")
    
    # ユーザー確認
    try:
        response = input("\n🚀 すべてのダッシュボードを起動しますか？ (y/N): ").lower()
        if response != 'y':
            print("❌ 起動をキャンセルしました")
            return
    except KeyboardInterrupt:
        print("\n❌ 起動をキャンセルしました")
        return
    
    print("\n🚀 ダッシュボードを起動しています...")
    
    # 各ダッシュボードを別スレッドで起動
    threads = []
    for dashboard in DASHBOARDS:
        thread = threading.Thread(target=run_dashboard, args=(dashboard,), daemon=True)
        thread.start()
        threads.append(thread)
        startup_delay = CONFIG.get("settings", {}).get("startup_delay", 1)
        time.sleep(startup_delay)  # 起動間隔を空ける
    
    # ブラウザを開く
    browser_thread = threading.Thread(target=open_browsers, daemon=True)
    browser_thread.start()
    
    print(f"\n✅ {len(DASHBOARDS)} 個のダッシュボードを起動しました！")
    print("\n📊 ダッシュボード一覧:")
    for dashboard in DASHBOARDS:
        print(f"  • {dashboard['name']}: {dashboard['url']}")
    
    print("\n🛑 全てのダッシュボードを停止するには Ctrl+C を押してください")
    
    try:
        # メインスレッドを維持
        for thread in threads:
            thread.join()
    except KeyboardInterrupt:
        print("\n\n🛑 すべてのダッシュボードを停止します...")
        print("✅ 停止完了")

if __name__ == "__main__":
    main()