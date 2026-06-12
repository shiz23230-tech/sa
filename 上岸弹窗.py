import html
import random

import streamlit as st


MESSAGES = [
    "成功上岸",
    "前程似锦",
    "逢考必过",
    "金榜题名",
    "迎万难 赢万难 不负青春",
    "愿我们旗开得胜",
    "前路漫漫亦灿灿",
    "笔面第一",
    "梦想成真",
    "下一站：上岸",
    "关关难过关关过",
]

BG_COLORS = [
    "#ffd1dc",
    "#b9e3ff",
    "#c9f7d4",
    "#e7dbff",
    "#fff4b8",
    "#ffd6a5",
]


def generate_cards(count: int) -> list[dict[str, str | float | int]]:
    cards = []
    for _ in range(count):
        cards.append(
            {
                "text": random.choice(MESSAGES),
                "bg": random.choice(BG_COLORS),
                "left": random.randint(0, 78),
                "top": random.randint(2, 78),
                "delay": round(random.uniform(0.0, 2.2), 2),
                "rotate": random.randint(-8, 8),
            }
        )
    return cards


st.set_page_config(page_title="上岸弹窗", page_icon="🎉", layout="wide")

if "card_count" not in st.session_state:
    st.session_state.card_count = 24

if "cards" not in st.session_state:
    st.session_state.cards = generate_cards(st.session_state.card_count)

st.title("2025.12 上岸祝福墙")
st.caption("把桌面弹窗改成了网页版本：点击按钮后，会随机生成祝福卡片。")
st.info("网页端不能像 tkinter 一样同时创建很多系统窗口，这里改成了随机位置的漂浮祝福卡片效果。")

count = st.slider("祝福数量", min_value=6, max_value=80, value=st.session_state.card_count, step=2)

col1, col2 = st.columns(2)
with col1:
    if st.button("生成新的上岸祝福", use_container_width=True):
        st.session_state.card_count = count
        st.session_state.cards = generate_cards(count)
with col2:
    if st.button("来一波好运暴击", use_container_width=True):
        st.session_state.card_count = min(count + 10, 80)
        st.session_state.cards = generate_cards(st.session_state.card_count)

cards_html = "".join(
    f"""
    <div
        class="wish-card"
        style="
            left: {card['left']}%;
            top: {card['top']}%;
            background: {card['bg']};
            animation-delay: {card['delay']}s;
            --rotate: {card['rotate']}deg;
        "
    >
        {html.escape(str(card['text']))}
    </div>
    """
    for card in st.session_state.cards
)

st.markdown(
    f"""
    <style>
    .wish-stage {{
        position: relative;
        height: 76vh;
        min-height: 520px;
        margin-top: 12px;
        border-radius: 24px;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.7);
        background:
            radial-gradient(circle at top left, rgba(255, 255, 255, 0.95), transparent 35%),
            radial-gradient(circle at bottom right, rgba(255, 241, 199, 0.8), transparent 30%),
            linear-gradient(135deg, #fff9fb 0%, #eef7ff 55%, #f9fff0 100%);
        box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
    }}

    .wish-card {{
        position: absolute;
        width: 220px;
        min-height: 68px;
        padding: 16px 18px;
        border-radius: 18px;
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #4a3342;
        font-size: 22px;
        font-weight: 700;
        line-height: 1.35;
        box-shadow: 0 10px 22px rgba(77, 55, 79, 0.16);
        animation: float-card 4.8s ease-in-out infinite;
    }}

    @keyframes float-card {{
        0% {{
            transform: translateY(0px) rotate(var(--rotate));
        }}
        50% {{
            transform: translateY(-10px) rotate(calc(var(--rotate) + 1deg));
        }}
        100% {{
            transform: translateY(0px) rotate(var(--rotate));
        }}
    }}
    </style>
    <div class="wish-stage">
        {cards_html}
    </div>
    """,
    unsafe_allow_html=True,
)
