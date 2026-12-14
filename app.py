"""Đêm Giáng Sinh Của Nguyễn Hoàng Mỹ Dung — Interactive Step-by-Step Streamlit App."""

from __future__ import annotations
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

from scenes import render_music_widget, render_scene

# ============================================================================
# TÙY CHỈNH NỘI DUNG TẠI ĐÂY (anh có thể sửa lời chúc / voucher / tên bất kỳ lúc nào)
# ============================================================================
RECIPIENT_NAME = "Nguyễn Hoàng Mỹ Dung"
SENDER_NAME = "Cường"

WISH_TEXT = (
    "Chúc **Mỹ Dung** một mùa Giáng Sinh thật ấm áp, bình an và luôn rạng rỡ như ánh đèn đêm Noel.\n\n"
    "Cảm ơn em đã luôn ở bên, mang lại thật nhiều tiếng cười và những khoảnh khắc dịu dàng cho anh. "
    "Mong rằng mọi điều ước nhỏ bé nhất của em trong đêm nay đều trở thành sự thật!"
)

LOVE_NOTES = [
    ("🌟 Điều anh thích nhất", "Nụ cười của em luôn làm mọi mệt mỏi sau giờ làm tan biến hết."),
    ("☕ Khoảnh khắc bình yên", "Chỉ cần đi cùng em, ăn món em thích, nói chuyện vu vơ là đủ vui cả ngày."),
    ("❄️ Lời hứa mùa đông", "Dù trời có lạnh đến đâu, anh vẫn luôn là người giữ ấm cho bàn tay em."),
]

VOUCHER_ITEMS = [
    "🍽️ **1 buổi đi ăn** bất kỳ món nào Mỹ Dung thích nhất",
    "🎁 **1 món quà Giáng Sinh bí mật** anh tự tay chuẩn bị",
    "🎬 **1 buổi hẹn hò xem phim / đi dạo** theo lịch của em",
    "🤗 **Không giới hạn cái ôm & lời khen** — *không bao giờ hết hạn!*",
]

FINAL_LETTER = f"""
**Gửi {RECIPIENT_NAME} thương mến,**

Giáng Sinh này không cần điều gì quá lớn lao, chỉ mong em luôn khỏe mạnh, vui vẻ và thật hạnh phúc.
Mỗi bước em vừa bấm qua trên cây thông nhỏ này đều là chút tâm ý anh tự tay làm tặng riêng cho em.

Chúc em một mùa Noel thật ngọt ngào và một năm mới tràn đầy yêu thương bên anh! 🎄❤️

— *Mãi thương em, **{SENDER_NAME}*** ✨
"""
# ============================================================================

st.set_page_config(
    page_title=f"🎄 Merry Christmas — {RECIPIENT_NAME}",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom Christmas Midnight Theme CSS
st.markdown(
    """
<style>
  .stApp {
    background: radial-gradient(circle at 50% 0%, #102042 0%, #070f23 65%, #040814 100%);
    color: #f8fafc;
  }
  #MainMenu, footer, header { visibility: hidden; }
  .block-container {
    max-width: 780px !important;
    padding-top: 1.2rem !important;
    padding-bottom: 2.5rem !important;
  }
  .hero-title {
    text-align: center;
    font-size: 2rem; font-weight: 800;
    background: linear-gradient(90deg, #ffe8a3, #ffffff, #ffd166);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 0.25rem;
  }
  .hero-sub {
    text-align: center; color: #cbd5e1; font-size: 0.95rem; margin-bottom: 0.8rem;
  }
  .step-bar {
    display: flex; justify-content: center; gap: 8px; flex-wrap: wrap;
    margin: 0.4rem 0 1rem 0;
  }
  .step-pill {
    padding: 5px 12px; border-radius: 999px; font-size: 12px; font-weight: 600;
    border: 1px solid rgba(148, 163, 184, 0.25);
    background: rgba(15, 23, 42, 0.6); color: #94a3b8;
  }
  .step-pill.done {
    border-color: rgba(52, 211, 153, 0.5); color: #a7f3d0;
    background: rgba(16, 185, 129, 0.16);
  }
  .step-pill.active {
    border-color: rgba(255, 209, 102, 0.85); color: #ffe8a3;
    background: rgba(255, 209, 102, 0.18);
    box-shadow: 0 0 16px rgba(255, 209, 102, 0.22);
  }
  .glass-card {
    background: rgba(15, 26, 52, 0.72);
    border: 1px solid rgba(255, 214, 120, 0.28);
    border-radius: 18px;
    padding: 1.2rem 1.4rem;
    margin: 0.8rem 0;
    backdrop-filter: blur(10px);
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
  }
  .voucher-box {
    background: linear-gradient(135deg, rgba(185, 28, 28, 0.28), rgba(234, 179, 8, 0.18));
    border: 1.5px dashed rgba(253, 224, 71, 0.7);
    border-radius: 16px; padding: 1.1rem 1.3rem; margin-top: 0.6rem;
  }
  div.stButton > button {
    border-radius: 999px !important;
    font-weight: 700 !important;
    border: 1px solid rgba(255, 214, 120, 0.45) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
  }
  div.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 22px rgba(255, 209, 102, 0.25) !important;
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


# Header + Music Box
st.markdown('<div class="hero-title">🎄 Đêm Giáng Sinh Của Mỹ Dung ❄️</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="hero-sub">Gửi tặng <b>{RECIPIENT_NAME}</b> · Hành trình Giáng Sinh nhỏ từ {SENDER_NAME} ❤️</div>',
    unsafe_allow_html=True,
)
components.html(render_music_widget(), height=48)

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
        height=410,
    ),
    height=422,
)

# ============================================================================
# STEP 1: Cánh Cửa Đêm Đông
# ============================================================================
if cur == 1:
    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center;">
          <h3 style="color:#ffe8a3;margin-top:0;">✨ Chào {RECIPIENT_NAME}!</h3>
          <p style="color:#e2e8f0;font-size:1.02rem;line-height:1.6;">
            Ngoài trời tuyết đang rơi rồi kìa… Anh đã chuẩn bị một đêm Giáng Sinh nhỏ có cây thông,
            Ông Già Noel, tuần lộc mũi đỏ và 3 hộp quà bí mật chỉ dành riêng cho em.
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
          <h3 style="color:#ffe8a3;margin-top:0;">🎄 Bước 2: Cùng Trang Trí Cây Thông Noel</h3>
          <p style="color:#cbd5e1;margin-bottom:0;">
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
          <h3 style="color:#ffe8a3;margin-top:0;">🦌 Bước 3: Gọi Ông Già Noel & Tuần Lộc Rudolph</h3>
          <p style="color:#cbd5e1;margin-bottom:0;">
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
          <h3 style="color:#ffe8a3;margin-top:0;">🎁 Bước 4: Mở 3 Hộp Quà Bí Mật</h3>
          <p style="color:#cbd5e1;margin-bottom:0;">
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
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 💌 Quà 1: Lời Chúc Giáng Sinh")
        st.markdown(WISH_TEXT)
        st.markdown("</div>", unsafe_allow_html=True)

    if 2 in opened:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 📸 Quà 2: Góc Kỷ Niệm Của Hai Đứa")
        photos_dir = Path(__file__).parent / "photos"
        photo_files = sorted(
            p for p in photos_dir.glob("*")
            if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
        ) if photos_dir.exists() else []
        if photo_files:
            cols = st.columns(min(3, len(photo_files)))
            for idx, pf in enumerate(photo_files):
                with cols[idx % len(cols)]:
                    st.image(str(pf), use_container_width=True, caption=pf.stem.replace("_", " "))
        else:
            nc = st.columns(len(LOVE_NOTES))
            for col, (title, desc) in zip(nc, LOVE_NOTES):
                with col:
                    st.markdown(f"**{title}**\n\n{desc}")
        st.markdown("</div>", unsafe_allow_html=True)

    if 3 in opened:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🎟️ Quà 3: Voucher Tình Yêu Đặc Biệt")
        items_md = "\n".join(f"- {it}" for it in VOUCHER_ITEMS)
        st.markdown(f'<div class="voucher-box">\n\n{items_md}\n\n</div>', unsafe_allow_html=True)
        st.write("")
        if not st.session_state.voucher_claimed:
            if st.button("💖 Chốt nhận toàn bộ Voucher này!", type="primary", use_container_width=True):
                st.session_state.voucher_claimed = True
                st.balloons()
                st.rerun()
        else:
            st.success(f"🎉 Đã chốt đơn thành công! {SENDER_NAME} sẽ thực hiện ngay khi {RECIPIENT_NAME} yêu cầu ❤️")
        st.markdown("</div>", unsafe_allow_html=True)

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
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(FINAL_LETTER)
    st.markdown("</div>", unsafe_allow_html=True)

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
