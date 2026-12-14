"""Đêm Giáng Sinh Của Nguyễn Hoàng Mỹ Dung — Interactive Step-by-Step Streamlit App."""

from __future__ import annotations
import html
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

from scenes import render_music_widget, render_scene

# ============================================================================
# TÙY CHỈNH NỘI DUNG TẠI ĐÂY
# ============================================================================
RECIPIENT_NAME = "Nguyễn Hoàng Mỹ Dung"
SENDER_NAME = "Văn Túc"

WELCOME_TEXT = (
    "Chào em cô gái mùa đông của anh, anh làm web này để gửi lời chúc chân thành tới "
    "Cô gái mùa đông anh yêu, chúc em có 1 ngày Giáng Sinh hạnh phúc bên anh eo nha. "
    "Xem này là nhớ anh liền nha ❤️"
)

WISH_TEXT = (
    "Ahahahh dạo này em có vẻ buồn nên anh muốn làm cho em vui á, "
    "heheh để anh ôm Online em cái nha 🤗❤️"
)

LOVE_NOTES = [
    (
        "🌟 Điều anh thích nhất",
        "Thấy em luôn tích cực tràn đầy năng lượng, nhõng nhẽo bánh bèo với anh.",
    ),
    (
        "☕ Khoảnh khắc bình yên",
        "Được nắm tay trò chuyện vui vẻ bên nhaooooo á.",
    ),
    (
        "❄️ Lời hứa mùa đông",
        "Giáng sinh có anh iu - iu chiều em nè, mún gì anh cũng chiều á.",
    ),
]

VOUCHER_ITEMS = [
    "🍽️ <b>1 buổi đi ăn</b> bất kỳ món nào Mỹ Dung thích nhất",
    "🎁 <b>1 món quà Giáng Sinh bí mật</b> anh tự tay chuẩn bị",
    "🎬 <b>1 buổi hẹn hò xem phim / đi dạo</b> theo lịch của em",
    "🤗 <b>Không giới hạn cái ôm &amp; lời khen</b> — <i>không bao giờ hết hạn!</i>",
]

FINAL_LETTER_HTML = f"""
<p style="font-size:1.08rem;color:#ffe8a3;font-weight:700;margin-bottom:0.8rem;">
  Gửi {html.escape(RECIPIENT_NAME)} thương mến,
</p>
<p style="color:#f1f5f9;line-height:1.7;margin-bottom:0.8rem;">
  Giáng Sinh này không cần điều gì quá lớn lao, chỉ mong em luôn khỏe mạnh, vui vẻ và thật hạnh phúc.
  Mỗi bước em vừa bấm qua trên cây thông nhỏ này đều là chút tâm ý anh tự tay làm tặng riêng cho em.
</p>
<p style="color:#f1f5f9;line-height:1.7;margin-bottom:0.9rem;">
  Chúc em một mùa Noel thật ngọt ngào và một năm mới tràn đầy yêu thương bên anh! 🎄❤️
</p>
<p style="color:#fde68a;font-style:italic;font-weight:600;text-align:right;margin-bottom:0;">
  — Mãi thương em, <b>{html.escape(SENDER_NAME)}</b> ✨
</p>
"""
# ============================================================================

st.set_page_config(
    page_title=f"🎄 Merry Christmas — {RECIPIENT_NAME}",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Hardened Dark Theme CSS (fixes mobile Light Mode white-on-white issues completely)
st.markdown(
    """
<style>
  :root {
    color-scheme: dark !important;
  }
  html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: radial-gradient(circle at 50% 0%, #102042 0%, #070f23 65%, #040814 100%) !important;
    color: #f8fafc !important;
  }
  [data-testid="stHeader"], #MainMenu, footer, header {
    background: transparent !important;
    visibility: hidden;
  }
  .block-container {
    max-width: 780px !important;
    padding-top: 1rem !important;
    padding-bottom: 2.5rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
  }
  /* Force readable text on all Streamlit markdown & alerts regardless of phone Light Mode */
  [data-testid="stMarkdownContainer"],
  [data-testid="stMarkdownContainer"] p,
  [data-testid="stMarkdownContainer"] li,
  [data-testid="stMarkdownContainer"] span {
    color: #f1f5f9 !important;
  }
  [data-testid="stAlert"] {
    background: rgba(15, 31, 64, 0.88) !important;
    border: 1px solid rgba(147, 197, 253, 0.35) !important;
    color: #e2e8f0 !important;
    border-radius: 14px !important;
  }
  [data-testid="stAlert"] p {
    color: #e2e8f0 !important;
  }
  .hero-title {
    text-align: center;
    font-size: 1.9rem; font-weight: 800; line-height: 1.25;
    color: #ffe8a3 !important;
    text-shadow: 0 0 20px rgba(255, 209, 102, 0.35);
    margin-bottom: 0.25rem;
  }
  .hero-sub {
    text-align: center; color: #dbeafe !important; font-size: 0.95rem; margin-bottom: 0.7rem;
  }
  .step-bar {
    display: flex; justify-content: center; gap: 6px; flex-wrap: wrap;
    margin: 0.35rem 0 0.85rem 0;
  }
  .step-pill {
    padding: 5px 11px; border-radius: 999px; font-size: 12px; font-weight: 600;
    border: 1px solid rgba(148, 163, 184, 0.32);
    background: rgba(15, 23, 42, 0.78) !important; color: #cbd5e1 !important;
  }
  .step-pill.done {
    border-color: rgba(52, 211, 153, 0.55); color: #a7f3d0 !important;
    background: rgba(16, 185, 129, 0.2) !important;
  }
  .step-pill.active {
    border-color: rgba(255, 209, 102, 0.9); color: #ffe8a3 !important;
    background: rgba(255, 209, 102, 0.2) !important;
    box-shadow: 0 0 16px rgba(255, 209, 102, 0.24);
  }
  .glass-card {
    background: rgba(14, 26, 54, 0.88) !important;
    border: 1px solid rgba(255, 214, 120, 0.32) !important;
    border-radius: 18px;
    padding: 1.15rem 1.3rem;
    margin: 0.75rem 0;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.42);
    color: #f8fafc !important;
  }
  .glass-card h3, .glass-card h4 {
    color: #ffe8a3 !important;
    margin: 0 0 0.55rem 0;
  }
  .notes-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 10px;
    margin-top: 0.6rem;
  }
  .note-item {
    background: rgba(8, 17, 38, 0.72) !important;
    border: 1px solid rgba(255, 214, 120, 0.24);
    border-radius: 14px;
    padding: 0.85rem 0.9rem;
  }
  .note-title {
    color: #fde68a !important; font-weight: 700; font-size: 0.95rem; margin-bottom: 0.4rem;
  }
  .note-desc {
    color: #f1f5f9 !important; font-size: 0.92rem; line-height: 1.55;
  }
  .voucher-box {
    background: linear-gradient(135deg, rgba(185, 28, 28, 0.34), rgba(234, 179, 8, 0.2)) !important;
    border: 1.5px dashed rgba(253, 224, 71, 0.75);
    border-radius: 16px; padding: 1rem 1.2rem; margin-top: 0.5rem;
    color: #f8fafc !important;
  }
  .voucher-box ul {
    margin: 0; padding-left: 1.2rem;
  }
  .voucher-box li {
    color: #f8fafc !important; margin: 0.4rem 0; line-height: 1.55;
  }
  /* Force dark high-contrast buttons even when phone OS is in Light Mode */
  div.stButton > button,
  div.stButton > button[kind="secondary"] {
    background: linear-gradient(135deg, #162a52, #0f1d3a) !important;
    color: #fff3cc !important;
    border-radius: 999px !important;
    font-weight: 700 !important;
    border: 1px solid rgba(255, 214, 120, 0.5) !important;
    padding: 0.55rem 1.1rem !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
  }
  div.stButton > button p,
  div.stButton > button span {
    color: #fff3cc !important;
  }
  div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #e11d48, #dc2626) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255, 224, 140, 0.65) !important;
  }
  div.stButton > button[kind="primary"] p,
  div.stButton > button[kind="primary"] span {
    color: #ffffff !important;
  }
  div.stButton > button:disabled {
    background: rgba(16, 185, 129, 0.18) !important;
    border-color: rgba(52, 211, 153, 0.45) !important;
    color: #a7f3d0 !important;
    opacity: 0.92 !important;
  }
  div.stButton > button:disabled p,
  div.stButton > button:disabled span {
    color: #a7f3d0 !important;
  }
  div.stButton > button:hover:not(:disabled) {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 22px rgba(255, 209, 102, 0.25) !important;
  }
  @media (max-width: 640px) {
    .hero-title { font-size: 1.45rem; }
    .hero-sub { font-size: 0.88rem; }
    .notes-grid { grid-template-columns: 1fr; }
    .glass-card { padding: 1rem 1rem; }
  }
</style>
""",
    unsafe_allow_html=True,
)

# Initialize session state
DEFAULTS = {
    "step": 1,
    "ornaments": False,
    "lights": False,
    "star": False,
    "santa_called": False,
    "gifts_opened": [],
    "voucher_claimed": False,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = list(v) if isinstance(v, list) else v


def go(step_num: int) -> None:
    st.session_state.step = max(1, min(5, step_num))


# Header + Auto-play Music Box
st.markdown('<div class="hero-title">🎄 Đêm Giáng Sinh Của Mỹ Dung ❄️</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="hero-sub">Gửi tặng <b>{html.escape(RECIPIENT_NAME)}</b> · Hành trình Giáng Sinh nhỏ từ <b>{html.escape(SENDER_NAME)}</b> ❤️</div>',
    unsafe_allow_html=True,
)
components.html(render_music_widget(autoplay=True), height=48)

# Step Progress Indicator
STEP_LABELS = [
    (1, "1. Mở cửa"),
    (2, "2. Cây thông"),
    (3, "3. Ông già Noel"),
    (4, "4. Mở quà"),
    (5, "5. Pháo hoa"),
]
cur = st.session_state.step
pills_html = []
for num, lbl in STEP_LABELS:
    cls = "active" if num == cur else "done" if num < cur else ""
    prefix = "✓ " if num < cur else ""
    pills_html.append(f'<span class="step-pill {cls}">{prefix}{lbl}</span>')
st.markdown(f'<div class="step-bar">{"".join(pills_html)}</div>', unsafe_allow_html=True)

# Animated Canvas Scene
components.html(
    render_scene(
        step=cur,
        recipient=RECIPIENT_NAME,
        ornaments=st.session_state.ornaments,
        lights=st.session_state.lights,
        star=st.session_state.star,
        santa_called=st.session_state.santa_called,
        gifts_opened=st.session_state.gifts_opened,
        height=400,
    ),
    height=412,
)

# ============================================================================
# STEP 1: Cánh Cửa Đêm Đông
# ============================================================================
if cur == 1:
    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center;">
          <h3>✨ Chào {html.escape(RECIPIENT_NAME)}!</h3>
          <p style="color:#f1f5f9;font-size:1.02rem;line-height:1.68;margin-bottom:0;">
            {html.escape(WELCOME_TEXT)}
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, c_mid, _ = st.columns([1, 2, 1])
    with c_mid:
        if st.button("🚪 Mở cánh cửa Giáng Sinh ✨", type="primary", use_container_width=True):
            go(2)
            st.rerun()

# ============================================================================
# STEP 2: Tự Tay Trang Trí Cây Thông Noel
# ============================================================================
elif cur == 2:
    st.markdown(
        """
        <div class="glass-card" style="text-align:center;">
          <h3>🎄 Bước 2: Cùng Trang Trí Cây Thông Noel</h3>
          <p style="color:#dbeafe;margin-bottom:0;">
            Em bấm lần lượt 3 món đồ bên dưới để thắp sáng cây thông nhé!
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        lbl1 = "✅ Đã treo quả châu" if st.session_state.ornaments else "🔴 1. Treo quả châu"
        if st.button(lbl1, use_container_width=True, disabled=st.session_state.ornaments):
            st.session_state.ornaments = True
            st.rerun()
    with c2:
        lbl2 = "✅ Đã bật dây đèn" if st.session_state.lights else "💡 2. Bật dây đèn LED"
        if st.button(lbl2, use_container_width=True, disabled=st.session_state.lights):
            st.session_state.lights = True
            st.rerun()
    with c3:
        lbl3 = "✅ Đã đặt ngôi sao" if st.session_state.star else "⭐ 3. Đặt ngôi sao đỉnh"
        if st.button(lbl3, use_container_width=True, disabled=st.session_state.star):
            st.session_state.star = True
            st.rerun()

    all_decorated = st.session_state.ornaments and st.session_state.lights and st.session_state.star
    st.write("")
    nav_l, nav_r = st.columns([1, 2])
    with nav_l:
        if st.button("← Quay lại", use_container_width=True):
            go(1)
            st.rerun()
    with nav_r:
        if all_decorated:
            if st.button("🦌 Cây thông đẹp quá! Đi gọi Ông Già Noel →", type="primary", use_container_width=True):
                go(3)
                st.rerun()
        else:
            st.info("✨ Hãy hoàn thành đủ 3 bước trang trí để mở tiếp hành trình nhé!")

# ============================================================================
# STEP 3: Ông Già Noel & Cỗ Xe Tuần Lộc Bay Qua
# ============================================================================
elif cur == 3:
    st.markdown(
        """
        <div class="glass-card" style="text-align:center;">
          <h3>🦌 Bước 3: Gọi Ông Già Noel &amp; Tuần Lộc Rudolph</h3>
          <p style="color:#dbeafe;margin-bottom:0;">
            Cây thông sáng rực rồi! Bấm chuông gọi Ông Già Noel bay ngang bầu trời trăng thả quà xuống nhé!
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if not st.session_state.santa_called:
        _, mid, _ = st.columns([1, 2, 1])
        with mid:
            if st.button("🔔 Rung chuông gọi Ông Già Noel!", type="primary", use_container_width=True):
                st.session_state.santa_called = True
                st.snow()
                st.rerun()
    else:
        st.success("🎅 Ho Ho Ho! Ông Già Noel đã thả 3 hộp quà bí mật xuống gốc cây thông cho Mỹ Dung rồi!")

    st.write("")
    nav_l, nav_r = st.columns([1, 2])
    with nav_l:
        if st.button("← Quay lại", use_container_width=True):
            go(2)
            st.rerun()
    with nav_r:
        if st.session_state.santa_called:
            if st.button("🎁 Đến mở 3 hộp quà bí mật →", type="primary", use_container_width=True):
                go(4)
                st.rerun()

# ============================================================================
# STEP 4: Mở 3 Hộp Quà Bí Mật
# ============================================================================
elif cur == 4:
    st.markdown(
        """
        <div class="glass-card" style="text-align:center;">
          <h3>🎁 Bước 4: Mở 3 Hộp Quà Bí Mật</h3>
          <p style="color:#dbeafe;margin-bottom:0;">
            Bấm mở từng hộp quà bên dưới để xem bên trong có gì nhé!
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    opened = set(st.session_state.gifts_opened)
    g1, g2, g3 = st.columns(3)
    with g1:
        if st.button("✅ Quà 1 · Lời chúc" if 1 in opened else "🎁 Mở Hộp Quà 1", use_container_width=True):
            if 1 not in opened:
                st.session_state.gifts_opened.append(1)
                st.rerun()
    with g2:
        if st.button("✅ Quà 2 · Kỷ niệm" if 2 in opened else "🎁 Mở Hộp Quà 2", use_container_width=True):
            if 2 not in opened:
                st.session_state.gifts_opened.append(2)
                st.rerun()
    with g3:
        if st.button("✅ Quà 3 · Voucher" if 3 in opened else "🎁 Mở Hộp Quà 3", use_container_width=True):
            if 3 not in opened:
                st.session_state.gifts_opened.append(3)
                st.rerun()

    if 1 in opened:
        st.markdown(
            f"""
            <div class="glass-card">
              <h4>💌 Quà 1: Lời Chúc Giáng Sinh</h4>
              <p style="color:#f1f5f9;font-size:1.02rem;line-height:1.68;margin-bottom:0;">
                {html.escape(WISH_TEXT)}
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if 2 in opened:
        photos_dir = Path(__file__).parent / "photos"
        photo_files = (
            sorted(
                p for p in photos_dir.glob("*")
                if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
            )
            if photos_dir.exists()
            else []
        )
        notes_cards = "".join(
            f'<div class="note-item"><div class="note-title">{html.escape(t)}</div>'
            f'<div class="note-desc">{html.escape(d)}</div></div>'
            for t, d in LOVE_NOTES
        )
        st.markdown(
            f"""
            <div class="glass-card">
              <h4>📸 Quà 2: Góc Kỷ Niệm Của Hai Đứa</h4>
              <div class="notes-grid">{notes_cards}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if photo_files:
            cols = st.columns(min(3, len(photo_files)))
            for idx, pf in enumerate(photo_files):
                with cols[idx % len(cols)]:
                    st.image(str(pf), use_container_width=True, caption=pf.stem.replace("_", " "))

    if 3 in opened:
        voucher_li = "".join(f"<li>{it}</li>" for it in VOUCHER_ITEMS)
        st.markdown(
            f"""
            <div class="glass-card">
              <h4>🎟️ Quà 3: Voucher Tình Yêu Đặc Biệt</h4>
              <div class="voucher-box"><ul>{voucher_li}</ul></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if not st.session_state.voucher_claimed:
            if st.button("💖 Chốt nhận toàn bộ Voucher này!", type="primary", use_container_width=True):
                st.session_state.voucher_claimed = True
                st.balloons()
                st.rerun()
        else:
            st.success(f"🎉 Đã chốt đơn thành công! {SENDER_NAME} sẽ thực hiện ngay khi {RECIPIENT_NAME} yêu cầu ❤️")

    st.write("")
    nav_l, nav_r = st.columns([1, 2])
    with nav_l:
        if st.button("← Quay lại", use_container_width=True):
            go(3)
            st.rerun()
    with nav_r:
        if len(opened) == 3:
            if st.button("🎆 Mở màn Pháo Hoa & Thư Tay →", type="primary", use_container_width=True):
                go(5)
                st.rerun()
        else:
            st.info(f"🎁 Em mở hết cả 3 hộp quà ({len(opened)}/3) để xem màn pháo hoa cuối nhé!")

# ============================================================================
# STEP 5: Pháo Hoa & Thư Tay Giáng Sinh
# ============================================================================
elif cur == 5:
    st.markdown(f'<div class="glass-card">{FINAL_LETTER_HTML}</div>', unsafe_allow_html=True)

    c_l, c_m, c_r = st.columns(3)
    with c_l:
        if st.button("❄️ Thả thêm tuyết", use_container_width=True):
            st.snow()
    with c_m:
        if st.button("🎈 Thả bóng bay chúc mừng", use_container_width=True):
            st.balloons()
    with c_r:
        if st.button("🔄 Xem lại từ đầu", use_container_width=True):
            for k, v in DEFAULTS.items():
                st.session_state[k] = list(v) if isinstance(v, list) else v
            st.rerun()
