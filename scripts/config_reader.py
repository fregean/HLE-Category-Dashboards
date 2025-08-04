#!/usr/bin/env python3
"""
YAML設定ファイルから情報を読み取り、シェルスクリプト用の環境変数として出力するユーティリティ
"""

import yaml
import sys
from pathlib import Path

def load_config():
    """YAML設定ファイルを読み込み"""
    config_path = Path(__file__).parent.parent / "config" / "dashboard_config.yaml"
    try:
        with open(config_path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
        return config
    except FileNotFoundError:
        print(f"Error: Configuration file not found: {config_path}", file=sys.stderr)
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Error: YAML parsing error: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    """メイン処理"""
    if len(sys.argv) < 2:
        print("Usage: python config_reader.py [dashboard_list|settings]", file=sys.stderr)
        sys.exit(1)
    
    config = load_config()
    command = sys.argv[1]
    
    if command == "dashboard_list":
        # ダッシュボード一覧を出力（シェルスクリプト用）
        for key, dashboard in config["dashboards"].items():
            print(f"{key}:{dashboard['file']}:{dashboard['port']}")
    
    elif command == "settings":
        # 設定値を出力（シェルスクリプト用）
        settings = config.get("settings", {})
        print(f"STARTUP_DELAY={settings.get('startup_delay', 1)}")
        print(f"BROWSER_OPEN_DELAY={settings.get('browser_open_delay', 5)}")
        print(f"DEBUG_MODE={str(settings.get('debug_mode', True)).lower()}")
        print(f"BROWSER_AUTO_OPEN={str(settings.get('browser_auto_open', True)).lower()}")
    
    else:
        print(f"Error: Unknown command: {command}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()