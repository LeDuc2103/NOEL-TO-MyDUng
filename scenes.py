"""HTML5 Canvas & Web Audio animated scenes for 'Đêm Giáng Sinh Của Mỹ Dung'."""

from __future__ import annotations
import json


def _base_html(body: str, script: str, height: int = 410) -> str:
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%; height: {height}px; overflow: hidden;
    background: transparent;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }}
  .stage {{
    position: relative; width: 100%; height: {height}px;
    border-radius: 22px; overflow: hidden;
    background: radial-gradient(ellipse at 50% 0%, #162b56 0%, #0b1630 58%, #060c1b 100%);
    border: 1px solid rgba(255, 215, 130, 0.25);
    box-shadow: 0 20px 55px rgba(0, 0, 0, 0.55), inset 0 0 60px rgba(120, 175, 255, 0.08);
  }}
  canvas {{ display: block; width: 100%; height: 100%; }}
  .overlay-top {{
    position: absolute; top: 14px; left: 16px; right: 16px;
    display: flex; justify-content: space-between; align-items: center;
    pointer-events: none; z-index: 5;
  }}
  .pill {{
    background: rgba(8, 17, 38, 0.62);
    border: 1px solid rgba(255, 214, 120, 0.35);
    color: #ffe8a3; font-size: 12px; font-weight: 600;
    padding: 5px 12px; border-radius: 999px;
    backdrop-filter: blur(8px);
    letter-spacing: 0.3px;
  }}
  .caption {{
    position: absolute; bottom: 14px; left: 50%; transform: translateX(-50%);
    background: rgba(7, 15, 34, 0.72);
    border: 1px solid rgba(255, 220, 140, 0.28);
    color: #f8fafc; font-size: 13.5px; font-weight: 500;
    padding: 7px 18px; border-radius: 999px;
    white-space: nowrap; max-width: 92%; overflow: hidden; text-overflow: ellipsis;
    backdrop-filter: blur(8px); pointer-events: none; z-index: 5;
    box-shadow: 0 6px 20px rgba(0,0,0,0.35);
  }}
</style>
</head>
<body>
<div class="stage">
  {body}
</div>
<script>
{script}
</script>
</body>
</html>"""


def render_music_widget(autoplay: bool = True) -> str:
    """Compact Web Audio Jingle Bells music box widget with auto-play + first-tap unlock."""
    auto_js = "true" if autoplay else "false"
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: transparent; display: flex; justify-content: center; font-family: 'Segoe UI', system-ui, sans-serif; }}
  button {{
    display: inline-flex; align-items: center; gap: 8px;
    padding: 7px 16px; border-radius: 999px; cursor: pointer;
    border: 1px solid rgba(255, 214, 120, 0.5);
    background: linear-gradient(135deg, rgba(22, 43, 86, 0.94), rgba(14, 27, 56, 0.96));
    color: #ffe9a8; font-size: 13px; font-weight: 600;
    box-shadow: 0 6px 18px rgba(0,0,0,0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
  }}
  button:hover {{ transform: translateY(-1px); box-shadow: 0 8px 22px rgba(255,209,102,0.22); }}
  .dot {{ width: 8px; height: 8px; border-radius: 50%; background: #94a3b8; }}
  .on .dot {{ background: #34d399; box-shadow: 0 0 10px #34d399; }}
</style>
</head>
<body>
<button id="btn">
  <span class="dot"></span>
  <span id="lbl">🎵 Đang bật nhạc Noel (Jingle Bells)...</span>
</button>
<script>
(() => {{
  const AUTOPLAY = {auto_js};
  const btn = document.getElementById('btn');
  const lbl = document.getElementById('lbl');
  const MUTE_KEY = 'noel_mydung_muted';
  let ctx = null, timer = null, playing = false, idx = 0, unlocked = false;

  const N = {{
    C4:261.63, D4:293.66, E4:329.63, F4:349.23, G4:392.00, A4:440.00, B4:493.88,
    C5:523.25, D5:587.33, E5:659.25, F5:698.46, G5:783.99, R:0
  }};
  const SONG = [
    [N.E5,1],[N.E5,1],[N.E5,2], [N.E5,1],[N.E5,1],[N.E5,2],
    [N.E5,1],[N.G5,1],[N.C5,1.5],[N.D5,0.5],[N.E5,4],
    [N.F5,1],[N.F5,1],[N.F5,1.5],[N.F5,0.5],[N.F5,1],[N.E5,1],[N.E5,1],[N.E5,0.5],[N.E5,0.5],
    [N.E5,1],[N.D5,1],[N.D5,1],[N.E5,1],[N.D5,2],[N.G5,2],
    [N.E5,1],[N.E5,1],[N.E5,2], [N.E5,1],[N.E5,1],[N.E5,2],
    [N.E5,1],[N.G5,1],[N.C5,1.5],[N.D5,0.5],[N.E5,4],
    [N.F5,1],[N.F5,1],[N.F5,1.5],[N.F5,0.5],[N.F5,1],[N.E5,1],[N.E5,1],[N.E5,0.5],[N.E5,0.5],
    [N.G5,1],[N.G5,1],[N.F5,1],[N.D5,1],[N.C5,3],[N.R,1]
  ];

  function playNote(freq, durSec) {{
    if (!ctx || ctx.state !== 'running' || freq <= 0) return;
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    const osc2 = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = 'sine';
    osc2.type = 'triangle';
    osc.frequency.setValueAtTime(freq, now);
    osc2.frequency.setValueAtTime(freq * 2, now);
    gain.gain.setValueAtTime(0.001, now);
    gain.gain.exponentialRampToValueAtTime(0.11, now + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0008, now + durSec * 0.95);
    osc.connect(gain);
    const g2 = ctx.createGain();
    g2.gain.value = 0.22;
    osc2.connect(g2); g2.connect(gain);
    gain.connect(ctx.destination);
    osc.start(now); osc2.start(now);
    osc.stop(now + durSec); osc2.stop(now + durSec);
  }}

  function step() {{
    if (!playing) return;
    const [freq, beats] = SONG[idx % SONG.length];
    idx++;
    const ms = beats * 260;
    playNote(freq, ms / 1000);
    timer = setTimeout(step, ms);
  }}

  function setUi(isOn, waitingTap) {{
    btn.classList.toggle('on', isOn && !waitingTap);
    if (!isOn) lbl.textContent = '🎵 Bật nhạc hộp nhạc Noel (Jingle Bells)';
    else if (waitingTap) lbl.textContent = '🎵 Chạm màn hình để bật nhạc Noel ✨';
    else lbl.textContent = '🔊 Đang phát Jingle Bells (bấm để tắt)';
  }}

  function startMusic() {{
    try {{
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!ctx) ctx = new AC();
      const p = ctx.resume ? ctx.resume() : Promise.resolve();
      playing = true;
      try {{ sessionStorage.removeItem(MUTE_KEY); }} catch {{}}
      Promise.resolve(p).then(() => {{
        if (ctx.state === 'running') {{
          unlocked = true;
          setUi(true, false);
          clearTimeout(timer);
          step();
        }} else {{
          setUi(true, true);
        }}
      }}).catch(() => setUi(true, true));
    }} catch {{
      setUi(false, false);
    }}
  }}

  function stopMusic() {{
    playing = false;
    clearTimeout(timer);
    try {{ sessionStorage.setItem(MUTE_KEY, '1'); }} catch {{}}
    setUi(false, false);
  }}

  btn.addEventListener('click', (e) => {{
    e.stopPropagation();
    if (!playing || !unlocked) startMusic();
    else stopMusic();
  }});

  // Auto-unlock on first user gesture anywhere in page or parent Streamlit document
  const unlockOnce = () => {{
    let muted = false;
    try {{ muted = sessionStorage.getItem(MUTE_KEY) === '1'; }} catch {{}}
    if (muted || unlocked) return;
    startMusic();
  }};
  for (const ev of ['pointerdown', 'touchstart', 'click', 'keydown']) {{
    window.addEventListener(ev, unlockOnce, {{ passive: true }});
    try {{ window.parent?.document?.addEventListener(ev, unlockOnce, {{ passive: true }}); }} catch {{}}
  }}

  let mutedInit = false;
  try {{ mutedInit = sessionStorage.getItem(MUTE_KEY) === '1'; }} catch {{}}
  if (AUTOPLAY && !mutedInit) startMusic();
  else setUi(false, false);
}})();
</script>
</body>
</html>"""


def render_scene(
    step: int,
    recipient: str = "Nguyễn Hoàng Mỹ Dung",
    ornaments: bool = False,
    lights: bool = False,
    star: bool = False,
    santa_called: bool = False,
    gifts_opened: list[int] | None = None,
    height: int = 420,
) -> str:
    """Render the interactive 60fps HTML5 Canvas Christmas scene for the active step."""
    cfg = {
        "step": step,
        "recipient": recipient,
        "ornaments": ornaments,
        "lights": lights,
        "star": star,
        "santaCalled": santa_called,
        "giftsOpened": sorted(gifts_opened or []),
    }
    badge_map = {
        1: "❄️ Bước 1/5 · Đêm Đông Lấp Lánh",
        2: "🎄 Bước 2/5 · Thắp Sáng Cây Thông Noel",
        3: "🦌 Bước 3/5 · Ông Già Noel & Tuần Lộc",
        4: "🎁 Bước 4/5 · Mở 3 Hộp Quà Bí Mật",
        5: "🎆 Bước 5/5 · Pháo Hoa & Lời Chúc Giáng Sinh",
    }
    caption_map = {
        1: f"✨ Một món quà Giáng Sinh nhỏ dành riêng cho {recipient}",
        2: (
            "🌟 Cây thông đã sáng rực rỡ rồi! Sẵn sàng gọi Ông Già Noel thôi!"
            if (ornaments and lights and star)
            else "🎄 Bấm các nút bên dưới để tự tay trang trí cây thông nhé!"
        ),
        3: (
            "🎅 Ho Ho Ho! Ông Già Noel & tuần lộc Rudolph đang thả 3 hộp quà xuống nè!"
            if santa_called
            else "🌙 Bấm nút bên dưới để gọi Ông Già Noel & cỗ xe tuần lộc bay qua!"
        ),
        4: f"🎁 Đã mở {len(gifts_opened or [])}/3 hộp quà bí mật dưới gốc cây thông",
        5: "🎆 Chạm hoặc click bất kỳ đâu trên bầu trời để bắn thêm pháo hoa nhé!",
    }

    body = f"""
    <canvas id="c"></canvas>
    <div class="overlay-top">
      <div class="pill">{badge_map.get(step, '🎄 Merry Christmas')}</div>
      <div class="pill">❤️ {recipient}</div>
    </div>
    <div class="caption">{caption_map.get(step, '')}</div>
    """

    script = f"""
(() => {{
  const CFG = {json.dumps(cfg, ensure_ascii=False)};
  const canvas = document.getElementById('c');
  const ctx = canvas.getContext('2d');
  let W = 0, H = 0, DPR = Math.min(window.devicePixelRatio || 1, 2);

  function resize() {{
    const r = canvas.getBoundingClientRect();
    W = Math.max(320, r.width);
    H = Math.max(260, r.height);
    canvas.width = Math.round(W * DPR);
    canvas.height = Math.round(H * DPR);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }}
  resize();
  window.addEventListener('resize', resize);

  // Stars
  const stars = Array.from({{length: 75}}, () => ({{
    x: Math.random(), y: Math.random() * 0.62,
    r: 0.6 + Math.random() * 1.6,
    ph: Math.random() * Math.PI * 2,
    sp: 0.015 + Math.random() * 0.03
  }}));

  // 3-layer drifting snow
  const flakes = Array.from({{length: 95}}, (_, i) => {{
    const layer = i % 3;
    return {{
      x: Math.random() * 1200, y: Math.random() * 500,
      r: layer === 0 ? 1.2 : layer === 1 ? 2.1 : 3.2,
      vy: layer === 0 ? 0.45 : layer === 1 ? 0.85 : 1.35,
      vx: (Math.random() - 0.5) * 0.4,
      ph: Math.random() * Math.PI * 2,
      alpha: layer === 0 ? 0.42 : layer === 1 ? 0.72 : 0.92
    }};
  }});

  // Fireworks & hearts for Step 5 (and sparkle bursts)
  const sparks = [];
  const hearts = [];
  const FW_COLS = ['#ffd166', '#ff595e', '#8ac926', '#38bdf8', '#f472b6', '#ffffff', '#fb923c'];

  function launchFirework(tx, ty) {{
    const col = FW_COLS[Math.floor(Math.random() * FW_COLS.length)];
    const col2 = FW_COLS[Math.floor(Math.random() * FW_COLS.length)];
    const count = 42;
    for (let i = 0; i < count; i++) {{
      const ang = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.15;
      const spd = 1.4 + Math.random() * 3.6;
      sparks.push({{
        x: tx, y: ty,
        vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd,
        life: 0, maxLife: 46 + Math.random() * 24,
        color: i % 2 === 0 ? col : col2,
        size: 1.8 + Math.random() * 2.0
      }});
    }}
    // Floating heart at center
    hearts.push({{ x: tx, y: ty, vy: -0.7 - Math.random() * 0.5, life: 0, maxLife: 85, size: 10 + Math.random() * 6 }});
  }}

  if (CFG.step === 5) {{
    canvas.style.cursor = 'pointer';
    canvas.addEventListener('pointerdown', (e) => {{
      const r = canvas.getBoundingClientRect();
      launchFirework(e.clientX - r.left, e.clientY - r.top);
    }});
  }}

  // Santa sleigh state (Step 3)
  let santaX = -220;
  const chutes = [
    {{ xOff: 0.34, y: -30, landed: false, color: '#ef4444', ribbon: '#fde047' }},
    {{ xOff: 0.50, y: -60, landed: false, color: '#3b82f6', ribbon: '#f8fafc' }},
    {{ xOff: 0.66, y: -90, landed: false, color: '#a855f7', ribbon: '#ffd166' }},
  ];
  const sleighTrail = [];

  function drawMoon(mx, my, mr) {{
    const g = ctx.createRadialGradient(mx, my, mr * 0.2, mx, my, mr * 3.1);
    g.addColorStop(0, 'rgba(255, 245, 200, 0.95)');
    g.addColorStop(0.32, 'rgba(255, 226, 140, 0.32)');
    g.addColorStop(1, 'rgba(255, 226, 140, 0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(mx, my, mr * 3.1, 0, Math.PI * 2); ctx.fill();

    ctx.fillStyle = '#fff5cc';
    ctx.beginPath(); ctx.arc(mx, my, mr, 0, Math.PI * 2); ctx.fill();
  }}

  function drawSnowGround() {{
    const grad = ctx.createLinearGradient(0, H - 90, 0, H);
    grad.addColorStop(0, '#e2f1ff');
    grad.addColorStop(1, '#b8d4f4');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.moveTo(0, H - 48);
    ctx.quadraticCurveTo(W * 0.25, H - 72, W * 0.52, H - 52);
    ctx.quadraticCurveTo(W * 0.78, H - 36, W, H - 58);
    ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.closePath();
    ctx.fill();
  }}

  function drawCozyCabin(cx, cy, t) {{
    // Cabin body
    ctx.fillStyle = '#4a2c20';
    ctx.fillRect(cx - 56, cy - 52, 112, 52);
    // Warm glowing window
    const glow = 0.78 + 0.22 * Math.sin(t * 0.04);
    ctx.fillStyle = `rgba(255, 208, 96, ${{glow}})`;
    ctx.fillRect(cx - 38, cy - 36, 28, 22);
    ctx.fillRect(cx + 12, cy - 36, 28, 22);
    // Window crossbars
    ctx.strokeStyle = '#4a2c20'; ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(cx - 24, cy - 36); ctx.lineTo(cx - 24, cy - 14);
    ctx.moveTo(cx - 38, cy - 25); ctx.lineTo(cx - 10, cy - 25);
    ctx.moveTo(cx + 26, cy - 36); ctx.lineTo(cx + 26, cy - 14);
    ctx.moveTo(cx + 12, cy - 25); ctx.lineTo(cx + 40, cy - 25);
    ctx.stroke();
    // Door
    ctx.fillStyle = '#7c2d12';
    ctx.fillRect(cx - 10, cy - 28, 20, 28);
    // Chimney + smoke
    ctx.fillStyle = '#7f1d1d';
    ctx.fillRect(cx + 26, cy - 86, 16, 30);
    for (let i = 0; i < 4; i++) {{
      const p = ((t * 0.6 + i * 22) % 88) / 88;
      ctx.fillStyle = `rgba(226, 232, 240, ${{(1 - p) * 0.42}})`;
      ctx.beginPath();
      ctx.arc(cx + 34 + Math.sin(p * 5 + i) * 10, cy - 90 - p * 44, 5 + p * 8, 0, Math.PI * 2);
      ctx.fill();
    }}
    // Snowy roof
    ctx.fillStyle = '#991b1b';
    ctx.beginPath();
    ctx.moveTo(cx - 72, cy - 50); ctx.lineTo(cx, cy - 94); ctx.lineTo(cx + 72, cy - 50);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#f1f5f9'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(cx - 70, cy - 50); ctx.lineTo(cx, cy - 94); ctx.lineTo(cx + 70, cy - 50);
    ctx.stroke();
  }}

  function drawStar(cx, cy, spikes, outerR, innerR, color, glowAlpha) {{
    ctx.save();
    if (glowAlpha > 0) {{
      const g = ctx.createRadialGradient(cx, cy, 2, cx, cy, outerR * 3.2);
      g.addColorStop(0, `rgba(255, 228, 120, ${{glowAlpha}})`);
      g.addColorStop(1, 'rgba(255, 228, 120, 0)');
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(cx, cy, outerR * 3.2, 0, Math.PI * 2); ctx.fill();
    }}
    ctx.fillStyle = color;
    ctx.beginPath();
    let rot = (Math.PI / 2) * 3;
    const step = Math.PI / spikes;
    ctx.moveTo(cx, cy - outerR);
    for (let i = 0; i < spikes; i++) {{
      ctx.lineTo(cx + Math.cos(rot) * outerR, cy + Math.sin(rot) * outerR);
      rot += step;
      ctx.lineTo(cx + Math.cos(rot) * innerR, cy + Math.sin(rot) * innerR);
      rot += step;
    }}
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }}

  function drawTree(cx, baseY, scale, opts, t) {{
    ctx.save();
    ctx.translate(cx, baseY);
    ctx.scale(scale, scale);

    // Trunk
    ctx.fillStyle = '#5c3a21';
    ctx.fillRect(-14, -26, 28, 30);

    // 4 pine tiers
    const tiers = [
      {{ y: -22, w: 96, h: 66, c1: '#0f5132', c2: '#198754' }},
      {{ y: -64, w: 80, h: 60, c1: '#115e3b', c2: '#1fa064' }},
      {{ y: -102, w: 62, h: 52, c1: '#146c43', c2: '#22b573' }},
      {{ y: -136, w: 42, h: 46, c1: '#198754', c2: '#2dd48f' }},
    ];
    for (const tr of tiers) {{
      const g = ctx.createLinearGradient(0, tr.y - tr.h, 0, tr.y);
      g.addColorStop(0, tr.c2); g.addColorStop(1, tr.c1);
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.moveTo(0, tr.y - tr.h);
      ctx.lineTo(-tr.w, tr.y);
      ctx.quadraticCurveTo(0, tr.y + 10, tr.w, tr.y);
      ctx.closePath();
      ctx.fill();
      // Subtle snow trim
      ctx.strokeStyle = 'rgba(235, 248, 255, 0.55)';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(-tr.w * 0.85, tr.y - 3);
      ctx.quadraticCurveTo(0, tr.y + 8, tr.w * 0.85, tr.y - 3);
      ctx.stroke();
    }}

    // Garland & twinkling LED lights
    if (opts.lights) {{
      const lightPts = [
        [-48,-36],[-26,-30],[0,-28],[28,-32],[50,-38],
        [-38,-74],[-14,-68],[12,-68],[38,-75],
        [-26,-110],[0,-105],[26,-111],
        [-14,-142],[14,-142],[0,-156]
      ];
      const cols = ['#ffd166','#ff595e','#38bdf8','#a7f3d0','#f472b6'];
      lightPts.forEach(([lx, ly], idx) => {{
        const pulse = 0.55 + 0.45 * Math.sin(t * 0.08 + idx * 0.9);
        const col = cols[idx % cols.length];
        const rg = ctx.createRadialGradient(lx, ly, 1, lx, ly, 14 * pulse);
        rg.addColorStop(0, col);
        rg.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = rg;
        ctx.beginPath(); ctx.arc(lx, ly, 14 * pulse, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath(); ctx.arc(lx, ly, 2.8, 0, Math.PI * 2); ctx.fill();
      }});
    }}

    // Ornaments
    if (opts.ornaments) {{
      const orbs = [
        [-60,-30,'#ef4444'], [-18,-44,'#facc15'], [34,-42,'#ec4899'], [62,-30,'#38bdf8'],
        [-42,-82,'#facc15'], [0,-82,'#ef4444'], [44,-82,'#a855f7'],
        [-22,-120,'#38bdf8'], [20,-120,'#ef4444'], [0,-148,'#facc15']
      ];
      orbs.forEach(([ox, oy, col], i) => {{
        const sway = Math.sin(t * 0.04 + i) * 1.4;
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.arc(ox + sway, oy, 6.2, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = 'rgba(255,255,255,0.65)';
        ctx.beginPath(); ctx.arc(ox + sway - 2, oy - 2, 1.8, 0, Math.PI * 2); ctx.fill();
      }});
    }}

    // Top star
    if (opts.star) {{
      const glow = 0.58 + 0.32 * Math.sin(t * 0.07);
      drawStar(0, -188, 5, 16, 7.5, '#fde047', glow);
    }}

    ctx.restore();
  }}

  function drawGiftBox(x, y, w, h, color, ribbon, opened, t) {{
    ctx.save();
    ctx.translate(x, y);
    if (!opened) {{
      const bob = Math.sin(t * 0.06 + x) * 1.5;
      ctx.translate(0, bob);
    }}
    // Box body
    ctx.fillStyle = color;
    ctx.fillRect(-w/2, -h, w, h);
    // Ribbon vertical
    ctx.fillStyle = ribbon;
    ctx.fillRect(-4, -h, 8, h);
    ctx.fillRect(-w/2, -h/2 - 3, w, 6);
    // Lid
    ctx.save();
    if (opened) {{
      ctx.translate(-w/2, -h);
      ctx.rotate(-0.65);
      ctx.fillStyle = color;
      ctx.fillRect(-3, -10, w + 6, 10);
      ctx.fillStyle = ribbon;
      ctx.fillRect(w/2 - 4, -10, 8, 10);
    }} else {{
      ctx.fillStyle = color;
      ctx.fillRect(-w/2 - 3, -h - 8, w + 6, 9);
      ctx.fillStyle = ribbon;
      ctx.fillRect(-4, -h - 8, 8, 9);
      // Bow
      ctx.strokeStyle = ribbon; ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(-7, -h - 11, 6, 4, -0.4, 0, Math.PI * 2);
      ctx.ellipse(7, -h - 11, 6, 4, 0.4, 0, Math.PI * 2);
      ctx.stroke();
    }}
    ctx.restore();
    if (opened) {{
      // Warm glow rising from opened box
      const g = ctx.createRadialGradient(0, -h, 2, 0, -h - 10, 30);
      g.addColorStop(0, 'rgba(255, 232, 130, 0.85)');
      g.addColorStop(1, 'rgba(255, 232, 130, 0)');
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(0, -h - 4, 30, 0, Math.PI * 2); ctx.fill();
    }}
    ctx.restore();
  }}

  function drawSantaSleigh(sx, sy, t) {{
    ctx.save();
    ctx.translate(sx, sy);
    const bob = Math.sin(t * 0.08) * 5;
    ctx.translate(0, bob);

    // Sleigh runners (gold)
    ctx.strokeStyle = '#fde047'; ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(-48, 14); ctx.lineTo(18, 14);
    ctx.quadraticCurveTo(32, 14, 34, 4);
    ctx.stroke();

    // Sleigh body (crimson red)
    ctx.fillStyle = '#dc2626';
    ctx.beginPath();
    ctx.moveTo(-42, 12); ctx.lineTo(16, 12); ctx.lineTo(24, -6);
    ctx.lineTo(-10, -6); ctx.lineTo(-22, -18); ctx.lineTo(-44, -14);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#fde047'; ctx.lineWidth = 2; ctx.stroke();

    // Gift sack
    ctx.fillStyle = '#92400e';
    ctx.beginPath(); ctx.ellipse(-28, -14, 13, 11, -0.2, 0, Math.PI * 2); ctx.fill();

    // Santa Claus!
    ctx.fillStyle = '#ef4444';
    ctx.beginPath(); ctx.arc(-4, -14, 11, 0, Math.PI * 2); ctx.fill(); // coat
    ctx.fillStyle = '#fde2c4';
    ctx.beginPath(); ctx.arc(-2, -26, 7.5, 0, Math.PI * 2); ctx.fill(); // face
    ctx.fillStyle = '#ffffff';
    ctx.beginPath(); ctx.arc(-1, -22, 6.5, 0, Math.PI); ctx.fill(); // beard
    // Santa hat
    ctx.fillStyle = '#dc2626';
    ctx.beginPath(); ctx.moveTo(-10, -30); ctx.lineTo(5, -30); ctx.lineTo(-8, -42); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(-10, -32, 16, 4);
    ctx.beginPath(); ctx.arc(-9, -42, 3, 0, Math.PI * 2); ctx.fill();

    // Reins
    ctx.strokeStyle = 'rgba(253, 224, 71, 0.75)'; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(16, -2); ctx.lineTo(118, -8); ctx.stroke();

    // 2 Reindeer (front one is Rudolph with glowing red nose!)
    [68, 118].forEach((rx, idx) => {{
      const gallop = Math.sin(t * 0.22 + idx * 1.4) * 5;
      ctx.save();
      ctx.translate(rx, -4 + gallop * 0.5);
      // Body
      ctx.fillStyle = '#8b5a2b';
      ctx.beginPath(); ctx.ellipse(0, 0, 14, 8, 0, 0, Math.PI * 2); ctx.fill();
      // Neck & head
      ctx.beginPath(); ctx.ellipse(14, -9, 7, 5, -0.3, 0, Math.PI * 2); ctx.fill();
      // Legs
      ctx.strokeStyle = '#6b4226'; ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(-8, 6); ctx.lineTo(-12 - gallop * 0.6, 16);
      ctx.moveTo(8, 6); ctx.lineTo(14 + gallop * 0.6, 16);
      ctx.stroke();
      // Antlers
      ctx.strokeStyle = '#d6a46c'; ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(12, -13); ctx.lineTo(9, -23); ctx.lineTo(14, -20);
      ctx.moveTo(15, -13); ctx.lineTo(18, -23);
      ctx.stroke();
      // Rudolph's glowing red nose!
      if (idx === 1) {{
        const ng = ctx.createRadialGradient(22, -9, 1, 22, -9, 11);
        ng.addColorStop(0, '#ff2a2a'); ng.addColorStop(1, 'rgba(255,42,42,0)');
        ctx.fillStyle = ng; ctx.beginPath(); ctx.arc(22, -9, 11, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#ff4d4d'; ctx.beginPath(); ctx.arc(22, -9, 2.8, 0, Math.PI * 2); ctx.fill();
      }}
      ctx.restore();
    }});
    ctx.restore();
  }}

  function drawHeart(x, y, size, alpha) {{
    ctx.save();
    ctx.translate(x, y);
    ctx.fillStyle = `rgba(255, 92, 138, ${{alpha}})`;
    ctx.beginPath();
    const s = size * 0.5;
    ctx.moveTo(0, s * 0.4);
    ctx.bezierCurveTo(-s, -s * 0.5, -s * 1.4, s * 0.8, 0, s * 1.6);
    ctx.bezierCurveTo(s * 1.4, s * 0.8, s, -s * 0.5, 0, s * 0.4);
    ctx.fill();
    ctx.restore();
  }}

  let tick = 0;
  function frame() {{
    tick++;
    ctx.clearRect(0, 0, W, H);

    // 1. Twinkling stars
    for (const s of stars) {{
      s.ph += s.sp;
      const a = 0.25 + 0.75 * Math.abs(Math.sin(s.ph));
      ctx.fillStyle = `rgba(255, 248, 220, ${{a}})`;
      ctx.beginPath(); ctx.arc(s.x * W, s.y * H, s.r, 0, Math.PI * 2); ctx.fill();
    }}

    // 2. Moon
    drawMoon(W * 0.82, H * 0.23, CFG.step === 3 ? 34 : 26);

    // 3. Snow ground
    drawSnowGround();

    // 4. Step-specific elements
    if (CFG.step === 1) {{
      drawTree(W * 0.22, H - 52, 0.72, {{ ornaments: true, lights: true, star: true }}, tick);
      drawTree(W * 0.79, H - 48, 0.68, {{ ornaments: true, lights: true, star: true }}, tick);
      drawCozyCabin(W * 0.50, H - 44, tick);
      ctx.textAlign = 'center';
      ctx.fillStyle = '#ffe8a3';
      ctx.font = '700 26px "Segoe UI", system-ui, sans-serif';
      ctx.shadowColor = 'rgba(255, 209, 102, 0.65)'; ctx.shadowBlur = 16;
      ctx.fillText('Merry Christmas', W * 0.5, H * 0.26);
      ctx.font = '600 20px "Segoe UI", system-ui, sans-serif';
      ctx.fillStyle = '#ffffff';
      ctx.fillText(CFG.recipient + ' ✨', W * 0.5, H * 0.35);
      ctx.shadowBlur = 0;
    }} else if (CFG.step === 2) {{
      drawTree(W * 0.5, H - 44, 1.28, {{ ornaments: CFG.ornaments, lights: CFG.lights, star: CFG.star }}, tick);
    }} else if (CFG.step === 3) {{
      drawTree(W * 0.5, H - 44, 1.08, {{ ornaments: true, lights: true, star: true }}, tick);
      if (CFG.santaCalled) {{
        santaX += 2.6;
        if (santaX > W + 240) santaX = -240;
        const santaY = H * 0.24 + Math.sin(santaX * 0.012) * 18;
        sleighTrail.push({{ x: santaX - 45, y: santaY + 8, life: 0 }});
        for (let i = sleighTrail.length - 1; i >= 0; i--) {{
          const tr = sleighTrail[i];
          tr.life++;
          if (tr.life > 34) {{ sleighTrail.splice(i, 1); continue; }}
          ctx.fillStyle = `rgba(255, 224, 115, ${{(1 - tr.life / 34) * 0.85}})`;
          ctx.beginPath(); ctx.arc(tr.x, tr.y + (Math.random()-0.5)*3, 2.3, 0, Math.PI * 2); ctx.fill();
        }}
        drawSantaSleigh(santaX, santaY, tick);

        // Parachuting gifts!
        chutes.forEach((ch, idx) => {{
          const gx = W * ch.xOff;
          const targetY = H - 36;
          if (!ch.landed) {{
            if (santaX > gx - 30 || ch.y > 0) ch.y += 1.55;
            if (ch.y >= targetY) {{ ch.y = targetY; ch.landed = true; }}
            if (ch.y > -10) {{
              // Tiny white parachute
              ctx.strokeStyle = 'rgba(255,255,255,0.65)'; ctx.lineWidth = 1.2;
              ctx.beginPath();
              ctx.moveTo(gx - 14, ch.y - 34); ctx.lineTo(gx - 8, ch.y - 18);
              ctx.moveTo(gx + 14, ch.y - 34); ctx.lineTo(gx + 8, ch.y - 18);
              ctx.stroke();
              ctx.fillStyle = 'rgba(255, 250, 240, 0.9)';
              ctx.beginPath(); ctx.arc(gx, ch.y - 34, 15, Math.PI, 0); ctx.fill();
              drawGiftBox(gx, ch.y, 26, 22, ch.color, ch.ribbon, false, tick);
            }}
          }} else {{
            drawGiftBox(gx, targetY, 26, 22, ch.color, ch.ribbon, false, tick);
          }}
        }});
      }}
    }} else if (CFG.step === 4) {{
      drawTree(W * 0.5, H - 52, 1.02, {{ ornaments: true, lights: true, star: true }}, tick);
      const opened = new Set(CFG.giftsOpened);
      const boxes = [
        {{ id: 1, x: W * 0.28, col: '#ef4444', rib: '#fde047', label: 'Quà 1' }},
        {{ id: 2, x: W * 0.50, col: '#3b82f6', rib: '#f8fafc', label: 'Quà 2' }},
        {{ id: 3, x: W * 0.72, col: '#a855f7', rib: '#ffd166', label: 'Quà 3' }},
      ];
      for (const b of boxes) {{
        drawGiftBox(b.x, H - 38, 42, 34, b.col, b.rib, opened.has(b.id), tick);
        ctx.fillStyle = opened.has(b.id) ? '#86efac' : '#fde68a';
        ctx.font = '700 12px "Segoe UI", system-ui, sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(opened.has(b.id) ? '✓ Đã mở' : b.label, b.x, H - 20);
      }}
    }} else if (CFG.step === 5) {{
      drawTree(W * 0.18, H - 46, 0.78, {{ ornaments: true, lights: true, star: true }}, tick);
      drawTree(W * 0.82, H - 46, 0.78, {{ ornaments: true, lights: true, star: true }}, tick);
      if (tick % 46 === 10) {{
        launchFirework(W * (0.18 + Math.random() * 0.64), H * (0.16 + Math.random() * 0.36));
      }}
      ctx.textAlign = 'center';
      ctx.shadowColor = 'rgba(255, 209, 102, 0.75)'; ctx.shadowBlur = 20;
      ctx.fillStyle = '#ffe8a3';
      ctx.font = '800 30px "Segoe UI", system-ui, sans-serif';
      ctx.fillText('Merry Christmas! 🎄', W * 0.5, H * 0.44);
      ctx.fillStyle = '#ffffff';
      ctx.font = '700 22px "Segoe UI", system-ui, sans-serif';
      ctx.fillText(CFG.recipient + ' ❤️', W * 0.5, H * 0.55);
      ctx.shadowBlur = 0;
    }}

    // 5. Fireworks & hearts
    for (let i = sparks.length - 1; i >= 0; i--) {{
      const sp = sparks[i];
      sp.life++;
      if (sp.life > sp.maxLife) {{ sparks.splice(i, 1); continue; }}
      sp.x += sp.vx; sp.y += sp.vy; sp.vy += 0.045;
      const a = 1 - sp.life / sp.maxLife;
      ctx.fillStyle = sp.color;
      ctx.globalAlpha = a;
      ctx.beginPath(); ctx.arc(sp.x, sp.y, sp.size, 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = 1;
    }}
    for (let i = hearts.length - 1; i >= 0; i--) {{
      const h = hearts[i];
      h.life++;
      if (h.life > h.maxLife) {{ hearts.splice(i, 1); continue; }}
      h.y += h.vy;
      drawHeart(h.x + Math.sin(h.life * 0.1) * 6, h.y, h.size, 1 - h.life / h.maxLife);
    }}

    // 6. Snowflakes (top layer)
    for (const f of flakes) {{
      f.y += f.vy;
      f.x += f.vx + Math.sin(tick * 0.02 + f.ph) * 0.35;
      if (f.y > H + 6) {{ f.y = -6; f.x = Math.random() * W; }}
      if (f.x > W + 6) f.x = -6;
      if (f.x < -6) f.x = W + 6;
      ctx.fillStyle = `rgba(255, 255, 255, ${{f.alpha}})`;
      ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2); ctx.fill();
    }}

    requestAnimationFrame(frame);
  }}
  requestAnimationFrame(frame);
}})();
"""
    return _base_html(body, script, height=height)
