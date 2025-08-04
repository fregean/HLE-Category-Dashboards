#!/bin/bash

# HLE カテゴリ別ダッシュボード一括起動スクリプト（YAML設定対応版）

echo "🎯 HLE カテゴリ別ダッシュボード一括起動"
echo "======================================"

# スクリプトのディレクトリに移動
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/.."

echo "📍 作業ディレクトリ: $(pwd)"

# 設定を読み込み
echo "⚙️  設定を読み込んでいます..."
eval "$(python scripts/config_reader.py settings)"

# 各ダッシュボードをバックグラウンドで起動
echo "🚀 ダッシュボードを起動しています..."

# 配列で管理
declare -a PIDS=()
declare -a NAMES=()
declare -a URLS=()

# YAML設定からダッシュボード情報を読み取り、動的に起動
while IFS=':' read -r key file port; do
    # ダッシュボード名を取得（設定ファイルから）
    name=$(python -c "
import yaml
from pathlib import Path
config_path = Path('config/dashboard_config.yaml')
with open(config_path, 'r', encoding='utf-8') as f:
    config = yaml.safe_load(f)
print(config['dashboards']['$key']['name'])
")
    
    echo "  • $name を起動中... (ポート: $port)"
    python "dashboards/$file" &
    PIDS+=($!)
    NAMES+=("$name")
    URLS+=("http://127.0.0.1:$port/")
    
    sleep "$STARTUP_DELAY"
done < <(python scripts/config_reader.py dashboard_list)

echo ""
echo "✅ ${#PIDS[@]} 個のダッシュボードを起動しました！"
echo ""
echo "📊 ダッシュボード一覧:"
for i in "${!NAMES[@]}"; do
    echo "  • ${NAMES[$i]}: ${URLS[$i]} (PID: ${PIDS[$i]})"
done

echo ""
echo "🌐 ${BROWSER_OPEN_DELAY}秒後にブラウザでダッシュボードを開きます..."
sleep "$BROWSER_OPEN_DELAY"

# ブラウザでURLを開く (macOS)
if command -v open >/dev/null 2>&1; then
    for url in "${URLS[@]}"; do
        open "$url"
        sleep 0.5
    done
# ブラウザでURLを開く (Linux)
elif command -v xdg-open >/dev/null 2>&1; then
    for url in "${URLS[@]}"; do
        xdg-open "$url"
        sleep 0.5
    done
else
    echo "⚠️  ブラウザを自動で開けませんでした。手動で以下のURLを開いてください:"
    for i in "${!NAMES[@]}"; do
        echo "  • ${NAMES[$i]}: ${URLS[$i]}"
    done
fi

echo ""
echo "🛑 全てのダッシュボードを停止するには Ctrl+C を押してください"

# シグナルハンドラーを設定
cleanup() {
    echo ""
    echo "🛑 ダッシュボードを停止しています..."
    for pid in "${PIDS[@]}"; do
        if kill -0 "$pid" 2>/dev/null; then
            kill "$pid"
        fi
    done
    echo "✅ すべてのダッシュボードを停止しました"
    exit 0
}

trap cleanup SIGINT SIGTERM

# プロセスが終了するまで待機
wait