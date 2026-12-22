import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Shadowrath: Unseen Ascent",
    page_icon="🥷",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parent
GAME_FILE = ROOT / "shadowrath_unseen_ascent.html"

if not GAME_FILE.exists():
    st.error(
        "Không tìm thấy shadowrath_unseen_ascent.html. "
        "Hãy đặt file này cùng thư mục với app.py."
    )
    st.stop()

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1rem;
        padding-bottom: .5rem;
        padding-left: 1.2rem;
        padding-right: 1.2rem;
    }

    [data-testid="stSidebar"] {
        min-width: 255px;
        max-width: 255px;
    }

    header[data-testid="stHeader"] {
        height: 2.4rem;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 9px;
        font-weight: 650;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "level" not in st.session_state:
    st.session_state.level = 1

if "run_id" not in st.session_state:
    st.session_state.run_id = 0

with st.sidebar:

    st.markdown("## 🥷 SHADOWRATH")
    st.caption("UNSEEN ASCENT · 2D STEALTH ACTION")

    selected_level = st.selectbox(
        "Chọn màn chơi",
        options=[1, 2],
        format_func=lambda n: (
            "Màn 1 — The Silent Courtyard"
            if n == 1
            else "Màn 2 — Ember Citadel"
        ),
        index=st.session_state.level - 1,
    )

    if selected_level != st.session_state.level:
        st.session_state.level = selected_level
        st.session_state.run_id += 1
        st.rerun()

    if st.button("↻ Chơi lại màn", use_container_width=True):
        st.session_state.run_id += 1
        st.rerun()

    if st.button(
        "➜ Chuyển sang màn còn lại",
        use_container_width=True
    ):
        st.session_state.level = (
            2 if st.session_state.level == 1 else 1
        )
        st.session_state.run_id += 1
        st.rerun()

    st.divider()

    st.markdown("### Điều khiển")

    st.markdown(
        """
        - **WASD / ↑↓←→** — Di chuyển
        - **Chuột trái / Space / J** — Chém / ám sát
        - **Chuột phải / Shift / K** — Shadow Step
        - **E / L** — Shinobi Cloak
        - **R** — Chơi lại màn
        - **Esc** — Tạm dừng / tiếp tục
        """
    )

    st.caption(
        "Mẹo: tiếp cận từ phía sau. "
        "Spearton chặn đòn trực diện bằng khiên; "
        "Shadow Step giúp vòng ra sau."
    )

    st.divider()

    st.caption(
        "Mục tiêu: hạ Commander mà không để "
        "toàn bộ pháo đài báo động."
    )

game_html = GAME_FILE.read_text(encoding="utf-8")

boot_script = f"""
<script>
window.SHADOWRATH_BOOT = {{
    level: {int(st.session_state.level)},
    runId: {int(st.session_state.run_id)}
}};
</script>
"""

game_html = game_html.replace(
    "</head>",
    boot_script + "\n</head>",
    1
)

components.html(
    game_html,
    height=760,
    scrolling=False
)
