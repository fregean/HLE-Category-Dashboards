import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
from pathlib import Path
from config_loader import get_data_file_path, get_visualization_settings, get_dashboard_config_by_file

# --- 1. データ読み込みと前処理 ---
# データファイルのパスを設定
data_path = get_data_file_path()

try:
    df = pd.read_csv(data_path)
    print(f"データを読み込みました: {data_path}")
    print(f"データ形状: {df.shape}")
except FileNotFoundError:
    print(f"エラー: '{data_path}' が見つかりません。")
    print("data/processed/ ディレクトリにファイルを配置してください。")
    df = pd.DataFrame()

# 基本的なデータ処理
if not df.empty:
    # Humanities/Social Scienceカテゴリでフィルタ
    df = df[df['category'] == 'Humanities/Social Science'].copy()
    print(f"Humanities/Social Scienceのデータ形状: {df.shape}")
    
    df['rationale_length'] = df['rationale'].astype(str).apply(len)
    df['question_length'] = df['question'].astype(str).apply(len)
    viz_settings = get_visualization_settings()
    difficulty_order = viz_settings.get("difficulty_order", ['Easy', 'Medium', 'Hard', 'Very Hard'])
    df['difficalty_en'] = pd.Categorical(df['difficalty_en'], categories=difficulty_order, ordered=True)
    # フィルタ用に分野のリストを取得
    available_topics = sorted(df['raw_subject'].unique())

# --- 2. Dashアプリケーションの定義 ---
app = dash.Dash(__name__)
server = app.server

# --- 3. スタイル定義 ---
SIDEBAR_STYLE = {
    "position": "fixed", "top": 0, "left": 0, "bottom": 0,
    "width": "20rem",
    "padding": "2rem 1rem", "background-color": "#f8f9fa",
    "overflowY": "auto"
}

CONTENT_STYLE = {
    "margin-left": "22rem",
    "margin-right": "2rem", "padding": "2rem 1rem",
}

# --- 4. レイアウト定義 ---

# --- コントロールパネルの定義 ---
controls = html.Div(
    [
        html.H4("コントロールパネル", style={'textAlign': 'center'}),
        html.Hr(),
        html.P("分野でフィルタ:"),
        dcc.Dropdown(
            id='topic-filter',
            options=[{'label': i, 'value': i} for i in available_topics],
            multi=True, placeholder="分野を選択..."
        ),
        html.Br(),
        html.P("難易度でフィルタ:"),
        dcc.Dropdown(
            id='difficulty-filter',
            options=[{'label': i, 'value': i} for i in difficulty_order],
            multi=True, placeholder="難易度を選択..."
        ),
    ]
)

# --- アプリ全体のレイアウト ---
app.layout = html.Div(
    [
        html.H1("Humanity's Last Exam | Humanities/Social Science Dashboard", style={'textAlign': 'center', 'marginBottom': '20px'}),
        html.Div(controls, style=SIDEBAR_STYLE),
        html.Div(
            [
                html.H2("人文・社会科学分野 & 難易度分析", style={'textAlign': 'center'}),
                html.Hr(),
                # 上段
                dcc.Graph(id='bubble-chart', style={'height': '70vh'}),
                html.Hr(),
                # 中段
                html.Div(
                    [
                        dcc.Graph(id='scatter-plot', style={'width': '49%', 'display': 'inline-block'}),
                        dcc.Graph(id='box-plot', style={'width': '49%', 'display': 'inline-block', 'float': 'right'})
                    ]
                ),
                html.Hr(),
                # 下段
                html.Div(
                    [
                        dcc.Graph(id='topic-pie-chart', style={'width': '49%', 'display': 'inline-block'}),
                        dcc.Graph(id='difficulty-bar-chart', style={'width': '49%', 'display': 'inline-block', 'float': 'right'})
                    ]
                ),
            ],
            style=CONTENT_STYLE
        )
    ]
)

# --- 5. コールバック (インタラクティブ機能) ---
@app.callback(
    [Output('bubble-chart', 'figure'),
     Output('scatter-plot', 'figure'),
     Output('box-plot', 'figure'),
     Output('topic-pie-chart', 'figure'),
     Output('difficulty-bar-chart', 'figure')],
    [Input('topic-filter', 'value'),
     Input('difficulty-filter', 'value')]
)
def update_graphs(selected_topics, selected_difficulties):
    filtered_df = df.copy()

    if selected_topics:
        filtered_df = filtered_df[filtered_df['raw_subject'].isin(selected_topics)]
    if selected_difficulties:
        filtered_df = filtered_df[filtered_df['difficalty_en'].isin(selected_difficulties)]

    if filtered_df.empty:
        empty_fig = {"layout": {"annotations": [{"text": "データがありません", "xref": "paper", "yref": "paper", "showarrow": False, "font": {"size": 20}}]}}
        return empty_fig, empty_fig, empty_fig, empty_fig, empty_fig

    # グラフ1: バブルチャート
    bubble_data = filtered_df.groupby(['raw_subject', 'difficalty_en'], observed=True)['rationale_length'].mean().reset_index().dropna()
    fig_bubble = px.scatter(
        bubble_data, x="difficalty_en", y="raw_subject", size="rationale_length", color="raw_subject",
        title="分野・難易度ごとの解答根拠の平均長",
        labels={"difficalty_en": "難易度", "raw_subject": "分野", "rationale_length": "根拠の平均長"},
        size_max=60, category_orders={"difficalty_en": difficulty_order}, template="plotly_white"
    )

    # グラフ2: 散布図
    fig_scatter = px.scatter(
        filtered_df, x="question_length", y="rationale_length", color="difficalty_en",
        log_x=True, log_y=True, title="問題文と解答根拠の長さの相関",
        labels={"question_length": "問題文の文字数(log)", "rationale_length": "解答根拠の文字数(log)", "difficalty_en": "難易度"},
        category_orders={"difficalty_en": difficulty_order},
        template="plotly_white",
        hover_data=['id']
    )

    # グラフ3: 箱ひげ図
    fig_boxplot = px.box(
        filtered_df, x="difficalty_en", y="rationale_length", log_y=True,
        title="解答根拠の文字数分布",
        labels={"difficalty_en": "難易度", "rationale_length": "解答根拠の文字数"},
        category_orders={"difficalty_en": difficulty_order}, color="difficalty_en", template="plotly_white"
    )

    # グラフ4: 分野の円グラフ
    topic_counts = filtered_df['raw_subject'].value_counts().reset_index()
    fig_pie = px.pie(topic_counts, names='raw_subject', values='count', title='分野の問題数割合', hole=0.3)
    fig_pie.update_traces(textposition='inside', textinfo='percent+label')

    # グラフ5: 難易度の棒グラフ
    difficulty_counts = filtered_df['difficalty_en'].value_counts().reset_index()
    fig_bar = px.bar(
        difficulty_counts, x='difficalty_en', y='count', text='count',
        title='難易度別の問題数', labels={'difficalty_en': '難易度', 'count': '問題数'}
    )
    fig_bar.update_traces(textposition='inside')
    fig_bar.update_layout(xaxis={'categoryorder':'array', 'categoryarray':difficulty_order})

    # アニメーション効果
    for fig in [fig_bubble, fig_scatter, fig_boxplot, fig_pie, fig_bar]:
        fig.update_layout(transition_duration=500)

    return fig_bubble, fig_scatter, fig_boxplot, fig_pie, fig_bar

# --- 6. アプリケーションの実行 ---
if __name__ == '__main__':
    dashboard_config = get_dashboard_config_by_file(Path(__file__).name)
    print("="*60)
    print(f"{dashboard_config['name']} Dashサーバーを起動します。")
    print(f"ブラウザで {dashboard_config['url']} を開いてください。")
    print("停止するには Ctrl+C を押してください。")
    print("="*60)
    app.run(debug=True, port=dashboard_config['port'])
