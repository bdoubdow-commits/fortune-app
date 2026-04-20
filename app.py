import streamlit as st
import plotly.graph_objects as go
import datetime
import json
import os
from collections import Counter

# --- ページ設定 ---
st.set_page_config(page_title="THE DESTINY - 数字が導く宿命", page_icon="🔮", layout="centered")

# --- 1. 画数・数値変換データ ---
alphabet_strokes = {
    'A': '3', 'B': '2', 'C': '1', 'D': '2', 'E': '4', 'F': '3', 'G': '1', 'H': '3', 'I': '1',
    'J': '2', 'K': '3', 'L': '2', 'M': '4', 'N': '3', 'O': '1', 'P': '2', 'Q': '2', 'R': '3',
    'S': '1', 'T': '2', 'U': '1', 'V': '2', 'W': '4', 'X': '2', 'Y': '3', 'Z': '3'
}

hiragana_strokes = {
    'あ': '3', 'い': '2', 'う': '2', 'え': '2', 'お': '3', 'か': '3', 'き': '4', 'く': '1', 'け': '3', 'こ': '2',
    'さ': '3', 'し': '1', 'す': '3', 'せ': '3', 'そ': '3', 'た': '4', 'ち': '2', 'つ': '1', 'て': '1', 'と': '2',
    'な': '4', 'に': '3', 'ぬ': '3', 'ね': '4', 'の': '1', 'は': '4', 'ひ': '2', 'ふ': '4', 'へ': '1', 'ほ': '5',
    'ま': '3', 'み': '2', 'む': '3', 'め': '2', 'も': '3', 'や': '3', 'ゆ': '2', 'よ': '2', 'ら': '2', 'り': '2',
    'る': '2', 'れ': '2', 'ろ': '1', 'わ': '2', 'を': '3', 'ん': '1'
}

blood_type_strokes = {"A型": "3", "B型": "2", "O型": "1", "AB型": "32"}

fortune_map = {
    '1': '勝負・独立', '2': '恋愛・対人', '3': '人気・表現', '4': '健康・安定', '5': '行動・変化',
    '6': '家庭・愛情', '7': '分析・投資', '8': '金運・成功', '9': 'カリスマ', '0': '潜在・逆転'
}

# 漢字辞書の読み込み（ファイルがあれば読み込む、なければ空の辞書）
kanji_strokes = {}
if os.path.exists("kanji_strokes.json"):
    with open("kanji_strokes.json", "r", encoding="utf-8") as f:
        kanji_strokes = json.load(f)

def get_stroke_string(text, stroke_dict):
    return "".join([stroke_dict.get(char.upper(), "") for char in text])

# --- 2. UI構築 ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    h1 { color: #d4af37; text-align: center; font-family: 'serif'; }
    </style>
    """, unsafe_allow_html=True)

st.title("🔮 THE DESTINY")
st.write("その名は数となり、数は運命を書き換える。")

with st.container():
    name_kanji = st.text_input("名前（漢字・ひらがな）", placeholder="例：小森葵")
    name_alpha = st.text_input("名前（アルファベット）", placeholder="例：KOMORI AOI")
    
    col1, col2 = st.columns(2)
    with col1:
        dob = st.date_input("生年月日", min_value=datetime.date(1900, 1, 1), value=datetime.date(1983, 12, 26))
    with col2:
        tob = st.time_input("出生時間", value=datetime.time(14, 30))
        
    blood_type = st.selectbox("血液型", ["A型", "B型", "O型", "AB型"])
    
    predict_button = st.button("運命を解析する")

# --- 3. 解析ロジック ---
if predict_button:
    # ひらがなと漢字の辞書を結合して処理
    combined_strokes = {**hiragana_strokes, **kanji_strokes}
    s1 = get_stroke_string(name_kanji, combined_strokes)
    s2 = get_stroke_string(name_alpha, alphabet_strokes)
    s3 = dob.strftime('%Y%m%d')
    s4 = tob.strftime('%H%M')
    s5 = blood_type_strokes.get(blood_type, "")
    
    all_numbers = s1 + s2 + s3 + s4 + s5
    counts = Counter(all_numbers)
    
    labels = [fortune_map[str(i)] for i in range(10)]
    values = [counts.get(str(i), 0) for i in range(10)]
    
    # --- 4. グラフ表示（Plotly） ---
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values + [values[0]],
        theta=labels + [labels[0]],
        fill='toself',
        fillcolor='rgba(212, 175, 55, 0.3)',
        line=dict(color='#d4af37', width=2),
        marker=dict(color='#d4af37', size=8)
    ))

    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, showticklabels=False, gridcolor="#444"),
            angularaxis=dict(gridcolor="#444", tickfont=dict(size=12, color="#eee"))
        ),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=20, b=20)
    )

    st.subheader("🌟 あなたの運命チャート")
    st.plotly_chart(fig, use_container_width=True)
    
    if counts:
        max_digit = max(counts, key=lambda x: counts[x])
        st.info(f"解析の結果、あなたの中心的な力は **【{fortune_map[max_digit]}】** に宿っています。")
    else:
        st.error("入力データから数字を抽出できませんでした。")
