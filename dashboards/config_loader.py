"""
設定ファイル読み込み用共通モジュール
各ダッシュボードで使用する設定情報をYAMLファイルから読み込む
"""

import yaml
from pathlib import Path

def load_dashboard_config():
    """YAML設定ファイルを読み込み、設定情報を返す"""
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

def get_data_file_path():
    """データファイルのパスを設定から取得"""
    config = load_dashboard_config()
    data_file = config.get("settings", {}).get("data_file", "data/hle_text_only_with_serial&difficalty.csv")
    return Path(__file__).parent.parent / data_file

def get_visualization_settings():
    """可視化設定を取得"""
    config = load_dashboard_config()
    return config.get("visualization", {})

def get_dashboard_config_by_file(filename):
    """ファイル名から該当するダッシュボード設定を取得"""
    config = load_dashboard_config()
    for dashboard_key, dashboard_config in config["dashboards"].items():
        if dashboard_config["file"] == filename:
            return dashboard_config
    return None