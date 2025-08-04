# 🎯 HLE カテゴリダッシュボード

学術カテゴリ別に**Humanity's Last Exam (HLE)**データセットを分析するためのインタラクティブダッシュボード群です。

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Dash](https://img.shields.io/badge/dash-2.14+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📊 概要

このプロジェクトは、HLEデータセットを探索するための8つのインタラクティブダッシュボードを提供し、それぞれが特定の学術カテゴリに焦点を当てています：

| カテゴリ | ポート | データセットサイズ | 説明 |
|----------|------|--------------|-------------|
| 📊 **Math** | 8058 | 976 問題 | 数学分野の問題分析 |
| 🧬 **Biology/Medicine** | 8051 | 222 問題 | 生物学・医学分野の問題分析 |
| 🧪 **Chemistry** | 8052 | 101 問題 | 化学分野の問題分析 |
| 💻 **Computer Science/AI** | 8053 | 224 問題 | コンピュータサイエンス・AI分野 |
| ⚙️ **Engineering** | 8054 | 64 問題 | 工学分野の問題分析 |
| 📚 **Humanities/Social Science** | 8055 | 193 問題 | 人文・社会科学分野 |
| 🔧 **Other** | 8056 | 176 問題 | その他分野の問題分析 |
| ⚛️ **Physics** | 8057 | 202 問題 | 物理学分野の問題分析 |

## 🚀 クイックスタート

### 前提条件

- Python 3.8+
- パッケージマネージャー：**pip**（推奨）または**Rye**

### インストール

1. **リポジトリをクローン**
   ```bash
   git clone https://github.com/your-username/hle-category-dashboards.git
   cd hle-category-dashboards
   ```

2. **依存関係をインストール**

   **オプションA：pipを使用（推奨）**
   ```bash
   pip install -r requirements.txt
   ```

   **オプションB：Ryeを使用**
   ```bash
   rye sync
   ```

### 使用方法

#### オプション1：全ダッシュボードを起動（推奨）

**Python Launcher:**
```bash
python scripts/launch_all_dashboards.py
```

**Shell Script:**
```bash
bash scripts/launch_all_dashboards.sh
```

#### オプション2：個別ダッシュボード
```bash
# Math dashboard
python dashboards/dashboard_math.py

# Biology/Medicine dashboard  
python dashboards/dashboard_biology_medicine.py

# その他のカテゴリ...
python dashboards/dashboard_[category].py
```

## 📈 ダッシュボードの機能

各ダッシュボードには以下が含まれています：

- **🎈 バブルチャート**：カテゴリと難易度別の平均rationale長
- **📊 散布図**：質問とrationale長の相関関係（対数スケール）
- **📦 箱ひげ図**：難易度別rationale文字数の分布
- **🥧 円グラフ**：サブカテゴリ別問題の分布
- **📊 棒グラフ**：難易度レベル別問題数

### インタラクティブ機能

- **フィルタリング**：サブカテゴリと難易度レベルでフィルタ
- **リアルタイム更新**：フィルタの変更に連動してすべてのチャートが動的に更新
- **レスポンシブデザイン**：デスクトップとモバイルデバイスに対応
- **マルチタブサポート**：複数のダッシュボードを同時実行

## 📁 プロジェクト構造

```
hle-category-dashboards/
├── README.md                           # このファイル
├── requirements.txt                    # Python依存関係 (pip)
├── pyproject.toml                     # プロジェクト設定 (Rye)
├── .gitignore                         # Git除外ルール
├── 
├── data/
│   └── hle_text_only_with_serial&difficalty.csv  # HLEデータセット
├── 
├── dashboards/                        # カテゴリダッシュボード
│   ├── __init__.py
│   ├── config_loader.py               # 設定ローダー
│   ├── dashboard_math.py
│   ├── dashboard_biology_medicine.py
│   ├── dashboard_chemistry.py
│   ├── dashboard_computer_science_ai.py
│   ├── dashboard_engineering.py
│   ├── dashboard_humanities_social_science.py
│   ├── dashboard_other.py
│   └── dashboard_physics.py
├── 
├── scripts/                           # ランチャースクリプト
│   ├── launch_all_dashboards.py
│   ├── launch_all_dashboards.sh
│   └── config_reader.py               # シェルスクリプト用設定ユーティリティ
├── 
├── config/                            # 設定ファイル
│   └── dashboard_config.yaml
└── 
└── docs/                              # ドキュメント
    └── usage.md
```

## 🔧 設定

すべてのダッシュボード設定は`config/dashboard_config.yaml`で管理されています。この集中設定は、すべてのダッシュボードとランチャースクリプトに自動的に適用されます。

### 完全な設定例

```yaml
# ダッシュボード定義
dashboards:
  math:
    name: "Math"
    file: "dashboard_math.py"
    port: 8058
    url: "http://127.0.0.1:8058/"
    category: "Math"
    description: "数学分野の問題分析"
    emoji: "📊"
    
  biology_medicine:
    name: "Biology/Medicine"
    file: "dashboard_biology_medicine.py"
    port: 8051
    url: "http://127.0.0.1:8051/"
    category: "Biology/Medicine"
    description: "生物学・医学分野の問題分析"
    emoji: "🧬"
    
  # ... その他のダッシュボード ...

# 一般設定
settings:
  data_file: "data/hle_text_only_with_serial&difficalty.csv"
  debug_mode: true
  browser_auto_open: true
  startup_delay: 1  # ダッシュボード起動間の秒数
  browser_open_delay: 5  # ブラウザを開くまでの待機秒数

# 可視化設定
visualization:
  difficulty_order: ["Easy", "Medium", "Hard", "Very Hard"]
  theme: "plotly_white"
  transition_duration: 500
  bubble_size_max: 60
```

### 設定機能

- **🔄 動的読み込み**：すべてのダッシュボードが設定ファイルから自動的に読み込み
- **🎯 集中管理**：ポート、URL、設定を一箇所で変更
- **⚙️ ランタイム設定**：起動遅延とブラウザ動作をカスタマイズ
- **🎨 可視化制御**：テーマとアニメーション設定
- **📁 パス管理**：データファイルの場所を設定可能

## 📊 データ構造

データセット（`data/hle_text_only_with_serial&difficalty.csv`）には以下が含まれています：

- **serial**：問題シーケンス番号
- **id**：一意の問題識別子
- **question**：問題文
- **answer**：正解
- **answer_type**：回答タイプ（multipleChoice、exactMatchなど）
- **author_name**：問題作成者
- **rationale**：詳細な説明
- **raw_subject**：学術科目・分野
- **category**：広範な学術カテゴリ
- **difficalty_en**：難易度レベル（Easy、Medium、Hard、Very Hard）
- **summary**：問題要約
- **len_rationale**：rationale文字数
- **len_question**：質問文字数

## 🎨 カスタマイズ

### 新しいカテゴリの追加

1. 既存のテンプレートを使用して`dashboards/`に新しいダッシュボードファイルを作成
2. `config/dashboard_config.yaml`にエントリを追加：
   ```yaml
   dashboards:
     new_category:
       name: "New Category"
       file: "dashboard_new_category.py"
       port: 8059
       url: "http://127.0.0.1:8059/"
       category: "New Category"
       description: "説明をここに"
       emoji: "📋"
   ```
3. **ランチャースクリプトの修正は不要** - 新しいダッシュボードを自動的に検出します！

### スタイリング

各ダッシュボードファイルの`SIDEBAR_STYLE`と`CONTENT_STYLE`変数を変更することで、ダッシュボードスタイルをカスタマイズできます。

## 🛠️ 開発

### テストの実行

**pipを使用：**
```bash
# 開発依存関係をインストール
pip install -e .[dev]

# テストを実行
pytest tests/
```

**Ryeを使用：**
```bash
# 開発依存関係を含めてインストール
rye sync

# テストを実行
rye run pytest tests/
```

### コードフォーマット

**pipを使用：**
```bash
black dashboards/ scripts/
```

**Ryeを使用：**
```bash
rye run black dashboards/ scripts/
```

## 📝 ライセンス

このプロジェクトはMITライセンスの下でライセンスされています。詳細は[LICENSE](LICENSE)ファイルをご覧ください。

## 🤝 コントリビューション

1. リポジトリをフォーク
2. 機能ブランチを作成（`git checkout -b feature/amazing-feature`）
3. 変更をコミット（`git commit -m 'Add amazing feature'`）
4. ブランチにプッシュ（`git push origin feature/amazing-feature`）
5. プルリクエストを開く

## 📧 お問い合わせ

- **プロジェクトメンテナー**：HLE Analytics Team
- **問題報告**：[GitHub Issues](https://github.com/your-username/hle-category-dashboards/issues)

## 🙏 謝辞

- **HLEデータセット**：Humanity's Last Exam研究チーム
- **Dashフレームワーク**：優れた可視化フレームワークを提供するPlotlyチーム
- **コントリビューター**：このプロジェクトの構築と改善に協力していただいたすべてのコントリビューター

## 📸 スクリーンショット

### Math Dashboard
![Math Dashboard](docs/screenshots/dashboard_math.png)

### Biology/Medicine Dashboard  
![Biology Dashboard](docs/screenshots/dashboard_biology.png)

---

**楽しい分析を！ 🎉**