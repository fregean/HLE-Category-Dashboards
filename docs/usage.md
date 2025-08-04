# 📖 使用ガイド

## はじめに

### 1. インストール

```bash
# Clone the repository
git clone https://github.com/your-username/hle-category-dashboards.git
cd hle-category-dashboards

# Install dependencies
# Option A: Using pip (Recommended)
pip install -r requirements.txt

# Option B: Using Rye
rye sync
```

### 2. データ設定

データセット `hle_text_only_with_serial&difficalty.csv` は `data/` ディレクトリに配置してください。このファイルには以下が含まれています：

- Humanity's Last Examから2,158の問題
- 8つの学術カテゴリ
- 難易度レベルと著者情報を含む問題メタデータ

## 起動方法

### 方法1: Python Launcher（推奨）

Python launcherは全てのダッシュボードを起動する最も信頼性の高い方法です：

```bash
python scripts/launch_all_dashboards.py
```

**機能:**
- ✅ 起動前のインタラクティブ確認
- ✅ 各ダッシュボードの進捗追跡
- ✅ 段階的なタイミングでの自動ブラウザ起動
- ✅ Ctrl+Cでの適切なシャットダウン
- ✅ エラーハンドリングとステータス報告

### 方法2: Shell Script

Unix系システム（macOS、Linux）向け：

```bash
bash scripts/launch_all_dashboards.sh
```

**機能:**
- ✅ 高速起動
- ✅ プロセスID追跡
- ✅ 自動ブラウザ起動（macOS/Linux）
- ✅ シグナルハンドリングによる適切なシャットダウン

### 方法3: 個別ダッシュボード起動

必要に応じて特定のダッシュボードを起動：

```bash
# Examples
python dashboards/dashboard_math.py
python dashboards/dashboard_physics.py
python dashboards/dashboard_computer_science_ai.py
```

## ダッシュボードURL

起動後、以下のURLでダッシュボードにアクセスできます：

| カテゴリ | URL | ポート |
|----------|-----|------|
| Math | http://127.0.0.1:8058/ | 8058 |
| Biology/Medicine | http://127.0.0.1:8051/ | 8051 |
| Chemistry | http://127.0.0.1:8052/ | 8052 |
| Computer Science/AI | http://127.0.0.1:8053/ | 8053 |
| Engineering | http://127.0.0.1:8054/ | 8054 |
| Humanities/Social Science | http://127.0.0.1:8055/ | 8055 |
| Other | http://127.0.0.1:8056/ | 8056 |
| Physics | http://127.0.0.1:8057/ | 8057 |

## ダッシュボードのナビゲーション

### コントロールパネル（左サイドバー）

各ダッシュボードには以下を含むコントロールパネルがあります：

1. **分野でフィルタ (Subject Filter)**
   - 複数選択ドロップダウン
   - 特定の学術分野でフィルタリング
   - 例：Mathematics、Applied Mathematics等

2. **難易度でフィルタ (Difficulty Filter)**
   - 複数選択ドロップダウン
   - Easy、Medium、Hard、Very Hardでフィルタリング

### メインコンテンツエリア

#### 1. Bubble Chart（上段）
- **X軸**: 難易度レベル
- **Y軸**: 学術分野
- **バブルサイズ**: 平均根拠文の長さ
- **色**: 分野カテゴリ化
- **用途**: 難易度別にどの分野が長い説明を持つかを特定

#### 2. Scatter Plot（中段左）
- **X軸**: 問題文の長さ（対数スケール）
- **Y軸**: 根拠文の長さ（対数スケール）
- **色**: 難易度レベル
- **ホバーデータ**: 問題ID
- **用途**: 問題の複雑さと説明詳細度の相関を分析

#### 3. Box Plot（中段右）
- **X軸**: 難易度レベル
- **Y軸**: 根拠文の長さ（対数スケール）
- **色**: 難易度レベル
- **用途**: 難易度による説明長さの分布を理解

#### 4. Pie Chart（下段左）
- **セグメント**: 学術分野
- **値**: 問題数
- **用途**: 分野間での問題の相対的分布を確認

#### 5. Bar Chart（下段右）
- **X軸**: 難易度レベル
- **Y軸**: 問題数
- **用途**: カテゴリ内の難易度分布を理解

## インタラクティブ機能

### フィルタリング
- 複数のフィルタを同時に適用
- フィルタはすべてのチャートにリアルタイムで影響
- すべてのオプションの選択を解除してフィルタをクリア

### カテゴリ間分析
- 異なるブラウザタブで複数のダッシュボードを開く
- 学術カテゴリ間でパターンを比較
- 整理のためにブラウザのタブグルーピングを使用

### リアルタイム更新
- すべてのチャートが500msのスムーズトランジションで更新
- ページリフレッシュ不要
- ウィンドウリサイズに対応

## 高度な使用方法

### カスタムポート設定

すべてのポートと設定は `config/dashboard_config.yaml` で管理されます。変更はすべてのダッシュボードとランチャースクリプトに自動的に適用されます：

```yaml
dashboards:
  math:
    name: "Math"
    file: "dashboard_math.py"
    port: 9000  # Change from default 8058
    url: "http://127.0.0.1:9000/"  # Update URL accordingly
    category: "Math"
    description: "数学分野の問題分析"
    emoji: "📊"
```

**手動でのファイル編集は不要** - すべてのダッシュボードがこの設定を自動的に読み込みます！

### 異なるネットワークインターフェースでの実行

外部接続を受け入れるために個別のダッシュボードファイルを変更できますが、本番環境での使用は推奨されません：

```python
# In each dashboard file, find the final app.run() call:
# Current:
app.run(debug=True, port=dashboard_config['port'])

# Change to:
app.run(debug=True, port=dashboard_config['port'], host='0.0.0.0')
```

**⚠️ セキュリティ警告**: 信頼できるネットワーク環境でのみ実行し、適切な認証を検討してください。

### パフォーマンス最適化

大規模データセットまたは低速システムの場合：

1. **デバッグモードを無効化**: `config/dashboard_config.yaml` で `debug_mode: false` を設定
2. **トランジション時間を短縮**: 設定で `transition_duration` を変更：
   ```yaml
   visualization:
     transition_duration: 100  # Faster transitions
   ```
3. **起動タイミングを調整**: 設定で起動遅延を変更：
   ```yaml
   settings:
     startup_delay: 0.5  # Faster dashboard startup
     browser_open_delay: 2  # Quicker browser opening
   ```

## トラブルシューティング

### よくある問題

#### ポートが既に使用中
```
Error: Address already in use
```
**解決策**: 既存のプロセスを終了するか、設定ファイルでポートを変更。

```bash
# Find and kill process using port 8058
lsof -ti:8058 | xargs kill -9
```

#### 依存関係の不足
```
ModuleNotFoundError: No module named 'dash'
```
**解決策**: 必要なモジュールをインストール
```bash
pip install -r requirements.txt
```

#### データファイルが見つからない
```
FileNotFoundError: data/hle_text_only_with_serial&difficalty.csv
```
**解決策**: データファイルが正確なファイル名で正しい場所にあることを確認。

#### ブラウザが自動的に開かない
- **macOS**: `open` コマンドをサポートするブラウザをインストール
- **Linux**: `xdg-open` ユーティリティをインストール
- **Windows**: Python launcherを使用するか、URLを手動で開く

### パフォーマンスの問題

ダッシュボードが遅い場合：
1. 利用可能なRAMを確認（ダッシュボードは全データセットを読み込み）
2. 未使用のブラウザタブを閉じる
3. 同時実行するダッシュボード数を減らすことを検討
4. より良いファイルI/OのためにSSDストレージを使用

### メモリ使用量

ダッシュボードあたりの概算メモリ使用量：
- **データセット読み込み**: ダッシュボードあたり約50MB
- **Dashアプリ**: ダッシュボードあたり約20-30MB
- **ブラウザレンダリング**: タブあたり約50-100MB

**全8ダッシュボード合計**: 1-2GB RAMを推奨

## ヒントとベストプラクティス

### 効率的なマルチダッシュボード使用

1. **関心のあるカテゴリから開始**: 少数のみ必要な場合はすべてのダッシュボードを起動しない
2. **ブラウザタブグループを使用**: 関連カテゴリでダッシュボードを整理
3. **頻繁に使用する組み合わせをブックマーク**: 反復分析のためにブラウザセッションを保存
4. **未使用のダッシュボードを閉じる**: システムリソースを解放

### 分析ワークフロー

#### 比較分析
1. 関連カテゴリのダッシュボードを起動（例：Math + Physics）
2. ダッシュボード間で類似のフィルタを適用
3. 別々のブラウザタブでパターンを比較
4. ドキュメント化のためにスクリーンショットを撮影

#### 詳細分析
1. すべてのカテゴリを使用した概要から開始
2. 興味深いパターンを特定
3. 特定のカテゴリダッシュボードを起動
4. 段階的に特定のフィルタを適用
5. 洞察をエクスポートまたはメモを取る

#### プレゼンテーション準備
1. プロフェッショナルな外観のためにHTML launcherを使用
2. 事前に特定のフィルタ組み合わせを準備
3. クリーンなスクリーンショットのためにフルスクリーンモードを使用
4. プレゼンテーション前にすべてのダッシュボードをテスト

## 他のツールとの連携

### Jupyter Notebooks
```python
# Access dashboard data programmatically
import pandas as pd
df = pd.read_csv('data/hle_text_only_with_serial&difficalty.csv')
math_data = df[df['category'] == 'Math']
```

### データエクスポート
```python
# Export filtered data for further analysis
filtered_data = df[
    (df['category'] == 'Physics') & 
    (df['difficalty_en'] == 'Hard')
]
filtered_data.to_csv('physics_hard_problems.csv')
```

### カスタム分析
独自のスクリプトでダッシュボードと同じデータ処理ロジックを使用：

```python
# Example: Replicate dashboard filtering logic
def filter_data(df, category, subjects=None, difficulties=None):
    filtered_df = df[df['category'] == category].copy()
    
    if subjects:
        filtered_df = filtered_df[filtered_df['raw_subject'].isin(subjects)]
    if difficulties:
        filtered_df = filtered_df[filtered_df['difficalty_en'].isin(difficulties)]
        
    return filtered_df
```