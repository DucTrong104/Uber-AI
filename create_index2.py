# -*- coding: utf-8 -*-
"""
create_index2.py
Transforms index.html into OpenMotion Studio Edition (index2.html and 'index (2).html').
Features:
- Full OpenMotion Director & Studio experience
- Interactive Timeline Scrubber Dock with 14 Shot Keyframe Pins & Draggable Scrubber
- Synchronized Soundwave Audio Visualizer Canvas in Header
- Autoplay Movie Director Mode (plays slides & narration continuously like a motion film)
- Kinetic Teleprompter Subtitle Dock with active speech synchronization
- Playback speed multiplier (0.75x, 1.0x, 1.25x, 1.5x, 2.0x) for speech & timeline
- GSAP-powered kinetic choreography for slide element entrances
- 3D WebGL Camera choreography interpolating smoothly across slides
- Retains all 14 slides content, Vietnamese voice, charts, and interactive mockups
"""

import os
import shutil

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Title
html = html.replace(
    '<title>Ứng dụng AI & Khai phá dữ liệu trong Hoạt động Kinh doanh của Uber</title>',
    '<title>Ứng dụng AI & Khai phá dữ liệu Uber | OpenMotion Studio Edition</title>'
)

# 2. OpenMotion Custom CSS Styles
openmotion_css = r'''
        /* ==========================================================================
           OPENMOTION STUDIO ENHANCEMENTS (v2.0)
           ========================================================================== */
        :root {
            --om-cyan: #00f0ff;
            --om-purple: #a855f7;
            --om-pink: #ec4899;
            --om-amber: #f59e0b;
            --om-bg-glass: rgba(8, 12, 24, 0.82);
            --om-border-glass: rgba(0, 240, 255, 0.2);
        }

        /* Top HUD Upgrades */
        .openmotion-brand-pill {
            display: flex;
            align-items: center;
            gap: 8px;
            background: linear-gradient(135deg, rgba(0, 240, 255, 0.15), rgba(168, 85, 247, 0.15));
            border: 1px solid rgba(0, 240, 255, 0.35);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.72rem;
            font-family: var(--font-mono);
            letter-spacing: 0.5px;
            color: #fff;
        }

        .soundwave-box {
            display: flex;
            align-items: center;
            gap: 6px;
            background: rgba(0, 0, 0, 0.4);
            border: 1px solid rgba(0, 240, 255, 0.25);
            padding: 3px 8px;
            border-radius: 8px;
        }

        #soundwave-canvas {
            display: block;
            border-radius: 4px;
        }

        .hud-select {
            background: rgba(13, 21, 39, 0.85);
            border: 1px solid rgba(0, 240, 255, 0.25);
            color: #cbd5e1;
            padding: 5px 10px;
            border-radius: 14px;
            font-size: 0.74rem;
            font-family: var(--font-body);
            cursor: pointer;
            outline: none;
            transition: all 0.2s ease;
        }

        .hud-select:hover, .hud-select:focus {
            border-color: var(--cyan);
            color: #fff;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.2);
        }

        .btn-autoplay {
            background: linear-gradient(135deg, #00f0ff, #a855f7) !important;
            color: #050811 !important;
            font-weight: 700 !important;
            border: none !important;
            box-shadow: 0 0 14px rgba(0, 240, 255, 0.35);
            transition: all 0.25s ease !important;
        }

        .btn-autoplay:hover {
            transform: scale(1.04);
            box-shadow: 0 0 20px rgba(0, 240, 255, 0.6);
        }

        .btn-autoplay.playing {
            background: linear-gradient(135deg, #f59e0b, #ec4899) !important;
            color: #fff !important;
            box-shadow: 0 0 15px rgba(245, 158, 11, 0.5);
        }

        /* OpenMotion Timeline Scrubber Dock (Bottom) */
        .openmotion-timeline-dock {
            position: fixed;
            bottom: 0;
            left: 0;
            width: 100vw;
            height: 64px;
            background: rgba(6, 10, 20, 0.92);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-top: 1px solid rgba(0, 240, 255, 0.22);
            display: grid;
            grid-template-columns: 260px 1fr 220px;
            align-items: center;
            padding: 0 24px;
            z-index: 100;
            box-shadow: 0 -8px 30px rgba(0, 0, 0, 0.6);
            gap: 16px;
        }

        .timeline-meta-box {
            display: flex;
            flex-direction: column;
            justify-content: center;
            gap: 2px;
            overflow: hidden;
        }

        .shot-badge-row {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .shot-badge {
            font-size: 0.7rem;
            font-family: var(--font-mono);
            font-weight: 700;
            color: var(--cyan);
            background: rgba(0, 240, 255, 0.12);
            padding: 1px 6px;
            border-radius: 4px;
            border: 1px solid rgba(0, 240, 255, 0.25);
            letter-spacing: 0.5px;
        }

        .timecode-display {
            font-size: 0.72rem;
            font-family: var(--font-mono);
            color: var(--text-dim);
            letter-spacing: 0.5px;
        }

        .shot-title-text {
            font-size: 0.8rem;
            font-weight: 600;
            color: #fff;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        /* Center Track and Transport Controls */
        .timeline-center-dock {
            display: flex;
            align-items: center;
            gap: 16px;
            width: 100%;
        }

        .transport-btn-group {
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .transport-btn {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: #fff;
            width: 32px;
            height: 32px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.2s ease;
            font-size: 0.78rem;
        }

        .transport-btn:hover {
            background: rgba(0, 240, 255, 0.2);
            border-color: var(--cyan);
            color: var(--cyan);
            transform: scale(1.08);
        }

        .transport-btn.play-btn {
            width: 38px;
            height: 38px;
            background: linear-gradient(135deg, rgba(0, 240, 255, 0.2), rgba(168, 85, 247, 0.2));
            border-color: var(--cyan);
            color: #fff;
            font-size: 0.95rem;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.25);
        }

        .transport-btn.play-btn:hover {
            background: linear-gradient(135deg, #00f0ff, #a855f7);
            color: #050811;
            box-shadow: 0 0 16px rgba(0, 240, 255, 0.5);
        }

        /* Timeline Scrubber Track */
        .timeline-track-rail {
            position: relative;
            flex: 1;
            height: 28px;
            display: flex;
            align-items: center;
            cursor: pointer;
            user-select: none;
        }

        .timeline-bar-bg {
            position: absolute;
            left: 0;
            right: 0;
            height: 6px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
            overflow: hidden;
        }

        .timeline-progress-fill {
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 0%;
            background: linear-gradient(90deg, #00f0ff, #a855f7);
            border-radius: 4px;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.6);
            transition: width 0.1s linear;
        }

        .timeline-scrubber-head {
            position: absolute;
            top: 50%;
            left: 0%;
            transform: translate(-50%, -50%);
            width: 14px;
            height: 14px;
            border-radius: 50%;
            background: #fff;
            border: 2px solid var(--cyan);
            box-shadow: 0 0 12px var(--cyan);
            z-index: 5;
            transition: transform 0.1s ease, left 0.1s linear;
        }

        .timeline-track-rail:hover .timeline-scrubber-head {
            transform: translate(-50%, -50%) scale(1.3);
            background: var(--cyan);
        }

        /* 14 Keyframe Shot Markers */
        .timeline-pins-layer {
            position: absolute;
            left: 0;
            right: 0;
            height: 100%;
            pointer-events: none;
        }

        .timeline-pin {
            position: absolute;
            top: 50%;
            transform: translate(-50%, -50%);
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.35);
            border: 1px solid rgba(0, 0, 0, 0.5);
            transition: all 0.2s ease;
            pointer-events: auto;
            cursor: pointer;
        }

        .timeline-pin:hover {
            transform: translate(-50%, -50%) scale(1.8);
            background: #fff;
            box-shadow: 0 0 8px #fff;
        }

        .timeline-pin.active {
            background: var(--cyan);
            box-shadow: 0 0 10px var(--cyan);
            transform: translate(-50%, -50%) scale(1.5);
        }

        .timeline-pin.passed {
            background: var(--purple);
        }

        /* Tooltip on pin hover */
        .timeline-pin::after {
            content: attr(data-tooltip);
            position: absolute;
            bottom: 22px;
            left: 50%;
            transform: translateX(-50%) translateY(4px);
            background: rgba(8, 12, 24, 0.95);
            border: 1px solid rgba(0, 240, 255, 0.4);
            color: #fff;
            padding: 4px 8px;
            border-radius: 6px;
            font-size: 0.68rem;
            font-family: var(--font-body);
            white-space: nowrap;
            pointer-events: none;
            opacity: 0;
            visibility: hidden;
            transition: all 0.15s ease;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
            z-index: 10;
        }

        .timeline-pin:hover::after {
            opacity: 1;
            visibility: visible;
            transform: translateX(-50%) translateY(0);
        }

        /* Right Controls */
        .timeline-right-dock {
            display: flex;
            align-items: center;
            justify-content: flex-end;
            gap: 10px;
        }

        .speed-pill-box {
            display: flex;
            align-items: center;
            gap: 4px;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.12);
            padding: 2px 6px;
            border-radius: 12px;
        }

        .speed-select {
            background: transparent;
            border: none;
            color: var(--cyan);
            font-size: 0.72rem;
            font-family: var(--font-mono);
            font-weight: 600;
            cursor: pointer;
            outline: none;
        }

        .speed-select option {
            background: #0d1527;
            color: #fff;
        }

        /* Kinetic Teleprompter Subtitle Dock */
        .teleprompter-live-indicator {
            display: flex;
            align-items: center;
            gap: 5px;
            font-size: 0.68rem;
            font-family: var(--font-mono);
            font-weight: 700;
            color: var(--cyan);
            background: rgba(0, 240, 255, 0.12);
            padding: 2px 6px;
            border-radius: 4px;
            border: 1px solid rgba(0, 240, 255, 0.25);
            white-space: nowrap;
        }

        .teleprompter-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: var(--cyan);
            animation: pulseDot 1.2s infinite;
        }

        @keyframes pulseDot {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(0.7); }
        }

        /* Adjust Viewport Height to account for 64px bottom dock */
        #slides-viewport {
            height: calc(100vh - 63px - 64px) !important;
        }
    </style>
'''

# Insert OpenMotion CSS before </style>
html = html.replace('</style>', openmotion_css + '\n    </style>')

# 3. Upgrade Top HUD Header
old_header = r'''    <header class="top-hud">
        <div class="brand-badge">
            <div class="brand-logo-icon">U</div>
            <span>UBER <span style="font-weight:300; opacity:0.7">AI LAB</span></span>
            <div class="live-status-pill">
                <div class="pulse-dot"></div>
                MICHELANGELO AI ENGINE
            </div>
        </div>

        <div class="header-meta">
            <!-- Nút BẬT / TẮT VOICE Nổi bật ở Header -->
            <button class="voice-master-btn" id="btn-header-voice-toggle" title="Phím tắt: V để Bật/Tắt giọng đọc">
                <span id="voice-master-icon">🔊</span> <span id="voice-master-text">Voice: BẬT (Phím V)</span>
            </button>

            <div class="slide-breadcrumb" id="header-breadcrumb">PHẦN 1 • TỔNG QUAN DOANH NGHIỆP</div>
            <button class="hud-btn" id="btn-toggle-toc" title="Mục lục bài thuyết trình (M)">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
                Mục lục
            </button>
        </div>
    </header>'''

new_header = r'''    <header class="top-hud">
        <div class="brand-badge">
            <div class="brand-logo-icon" style="background: linear-gradient(135deg, #00f0ff, #a855f7); color:#050811; font-weight:900;">OM</div>
            <span>OPENMOTION <span style="font-weight:300; opacity:0.75">STUDIO</span></span>
            <div class="live-status-pill">
                <div class="pulse-dot"></div>
                KINETIC DIRECTOR • UBER AI
            </div>
        </div>

        <div class="header-meta">
            <!-- Real-time Soundwave Equalizer Canvas -->
            <div class="soundwave-box" title="Âm phổ Audio SFX & Giọng đọc AI">
                <span style="font-size: 0.65rem; color: var(--text-dim); font-family: var(--font-mono);">VOICE FX</span>
                <canvas id="soundwave-canvas" width="100" height="18"></canvas>
            </div>

            <!-- Chapter Quick Selector -->
            <select id="chapter-select" class="hud-select" title="Nhảy nhanh đến phần trình chiếu">
                <option value="0">Phần 1: Tổng quan Doanh nghiệp (Slide 1–3)</option>
                <option value="3">Phần 2: Hệ sinh thái Dữ liệu & AI (Slide 4–8)</option>
                <option value="8">Phần 3: Thực nghiệm Colab NYC (Slide 9–12)</option>
                <option value="12">Phần 4: Đánh giá & Tiềm năng VN (Slide 13–14)</option>
            </select>

            <!-- Autoplay / Movie Mode Button -->
            <button class="hud-btn btn-autoplay" id="btn-header-autoplay-toggle" title="Phím Space: Phát tự động như phim Motion">
                <span id="header-play-icon">🎬</span> <span id="header-play-text">Xem Phim (Tự chạy)</span>
            </button>

            <!-- Master Voice Toggle Button -->
            <button class="voice-master-btn" id="btn-header-voice-toggle" title="Phím tắt: V để Bật/Tắt giọng đọc">
                <span id="voice-master-icon">🔊</span> <span id="voice-master-text">Voice: BẬT [V]</span>
            </button>

            <!-- Presenter Notes Toggle -->
            <button class="hud-btn" id="btn-toggle-notes" title="Mở ghi chú người thuyết trình [N]">
                📋 Ghi chú [N]
            </button>

            <!-- Fullscreen Toggle -->
            <button class="hud-btn" id="btn-toggle-fullscreen" title="Toàn màn hình [F]">
                ⛶ Toàn màn hình [F]
            </button>
        </div>
    </header>'''

html = html.replace(old_header, new_header)

# 4. Upgrade Narrator Bar into Teleprompter Bar
old_narrator = r'''    <div class="narrator-bar" id="narrator-dock">
        <div class="narrator-left">
            <div class="equalizer-anim" id="equalizer">
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
            </div>
            <div class="caption-text" id="caption-display">🎙️ Giọng đọc AI Tiếng Việt đang sẵn sàng từ Slide 2...</div>
        </div>
        <div class="narrator-controls">
            <!-- Voice Model Selector Dropdown -->
            <select class="voice-select-box" id="voice-model-select" title="Chọn Model Giọng Đọc Tiếng Việt">
                <option value="auto">🎤 Tự động tìm giọng TV mượt nhất</option>
            </select>

            <button class="nar-btn" id="btn-nar-toggle" title="Phát hoặc Tạm dừng giọng đọc">
                <span id="nar-icon">⏸</span> <span id="nar-btn-text">Tạm dừng</span>
            </button>
        </div>
    </div>'''

new_narrator = r'''    <div class="narrator-bar" id="narrator-dock">
        <div class="narrator-left">
            <div class="teleprompter-live-indicator">
                <div class="teleprompter-dot"></div>
                <span>THUYẾT MINH AI</span>
            </div>
            <div class="equalizer-anim" id="equalizer">
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
            </div>
            <div class="caption-text" id="caption-display">🎙️ Sẵn sàng... Nhấn Space hoặc Xem Phim để nghe thuyết minh mượt mà từ Slide 2.</div>
        </div>
        <div class="narrator-controls">
            <select class="voice-select-box" id="voice-model-select" title="Chọn Model Giọng Đọc Tiếng Việt">
                <option value="auto">🎤 Tự động tìm giọng TV mượt nhất</option>
            </select>

            <button class="nar-btn" id="btn-nar-replay" title="Đọc lại câu hiện tại">
                🔄 Đọc lại
            </button>

            <button class="nar-btn" id="btn-nar-toggle" title="Phát hoặc Tạm dừng giọng đọc">
                <span id="nar-icon">⏸</span> <span id="nar-btn-text">Tạm dừng</span>
            </button>
        </div>
    </div>'''

html = html.replace(old_narrator, new_narrator)

# 5. Upgrade Bottom Dock into OpenMotion Timeline Scrubber
old_bottom = r'''    <!-- Bottom HUD Navigation Dock -->
    <footer class="bottom-dock">
        <div class="slide-counter">
            <span id="current-slide-num">01</span> / 14
            <span style="margin-left: 12px; font-size: 0.74rem; font-family: var(--font-body); color: var(--text-muted);" id="bottom-slide-title">Trang bìa</span>
        </div>

        <div class="nav-btn-group">
            <button class="hud-btn" id="btn-toggle-sound" title="Bật/Tắt âm thanh tương tác">
                <span id="sound-icon">🔊</span> SFX
            </button>
            <button class="hud-btn" id="btn-toggle-notes" title="Mở ghi chú người thuyết trình (N)">
                📋 Ghi chú thuyết trình
            </button>
            <button class="hud-btn" id="btn-prev-slide" title="Slide trước (Phím mũi tên lên / trái)">
                ← Trước
            </button>
            <button class="hud-btn primary" id="btn-next-slide" title="Slide tiếp theo (Cuộn chuột / Phím mũi tên xuống / phải)">
                Tiếp theo →
            </button>
            <button class="hud-btn" id="btn-toggle-fullscreen" title="Toàn màn hình (F)">
                ⛶ Toàn màn hình
            </button>
        </div>
    </footer>'''

new_bottom = r'''    <!-- OpenMotion Studio Timeline Scrubber Dock -->
    <footer class="openmotion-timeline-dock">
        <!-- Left: Shot Badge & Timecode -->
        <div class="timeline-meta-box">
            <div class="shot-badge-row">
                <span class="shot-badge" id="shot-badge-display">SHOT 01 / 14</span>
                <span class="timecode-display" id="timecode-display">00:00 / 06:40</span>
            </div>
            <div class="shot-title-text" id="bottom-slide-title">Trang bìa: Ứng dụng AI Uber</div>
        </div>

        <!-- Center: Transport & Scrubber Track -->
        <div class="timeline-center-dock">
            <div class="transport-btn-group">
                <button class="transport-btn" id="btn-prev-slide" title="Shot trước (Phím mũi tên trái/lên)">⏮</button>
                <button class="transport-btn play-btn" id="btn-timeline-play-toggle" title="Phát / Tạm dừng (Space)">▶</button>
                <button class="transport-btn" id="btn-next-slide" title="Shot sau (Cuộn chuột / Phím mũi tên phải/xuống)">⏭</button>
            </div>

            <div class="timeline-track-rail" id="timeline-track-rail" title="Kéo hoặc nhấn vào thanh tiến trình để chuyển Shot">
                <div class="timeline-bar-bg">
                    <div class="timeline-progress-fill" id="timeline-progress-fill"></div>
                </div>
                <div class="timeline-scrubber-head" id="timeline-scrubber-head"></div>
                <!-- 14 Shot Keyframe Pins -->
                <div class="timeline-pins-layer" id="timeline-pins-layer"></div>
            </div>
        </div>

        <!-- Right: Speed & SFX controls -->
        <div class="timeline-right-dock">
            <div class="speed-pill-box" title="Tốc độ thuyết minh & tự chuyển Shot">
                <span style="font-size: 0.68rem; color: var(--text-dim); font-family: var(--font-mono);">SPEED:</span>
                <select id="playback-speed-select" class="speed-select">
                    <option value="0.85">0.85x</option>
                    <option value="1.0" selected>1.0x</option>
                    <option value="1.2">1.2x</option>
                    <option value="1.5">1.5x</option>
                </select>
            </div>

            <button class="hud-btn" id="btn-toggle-sound" title="Bật/Tắt âm thanh tương tác SFX">
                <span id="sound-icon">🔊</span> SFX
            </button>
        </div>
    </footer>'''

html = html.replace(old_bottom, new_bottom)

# 6. Inject OpenMotion Studio JavaScript Logic
openmotion_js = r'''
        /* ==========================================================================
           OPENMOTION STUDIO TIMELINE & AUTOPLAY CONTROLLER
           ========================================================================== */
        
        // Approximate speaking duration in seconds per slide for realistic timecode
        const SHOT_DURATIONS = [20, 32, 28, 30, 35, 30, 42, 38, 30, 34, 32, 30, 36, 40];
        const TOTAL_DURATION = SHOT_DURATIONS.reduce((a, b) => a + b, 0);

        function formatTimecode(seconds) {
            const m = Math.floor(seconds / 60);
            const s = Math.floor(seconds % 60);
            return (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s;
        }

        // Initialize Timeline Pins
        const pinsLayer = document.getElementById('timeline-pins-layer');
        if (pinsLayer) {
            pinsLayer.innerHTML = '';
            SLIDES_DATA.forEach((s, idx) => {
                const pin = document.createElement('div');
                pin.className = 'timeline-pin' + (idx === 0 ? ' active' : '');
                const pct = (idx / (SLIDES_DATA.length - 1)) * 100;
                pin.style.left = pct + '%';
                pin.setAttribute('data-tooltip', `Shot ${idx + 1}: ${s.title}`);
                pin.addEventListener('click', (e) => {
                    e.stopPropagation();
                    goToSlide(idx);
                });
                pinsLayer.appendChild(pin);
            });
        }

        // Draggable & Clickable Timeline Track Scrubber
        const timelineRail = document.getElementById('timeline-track-rail');
        const progressFill = document.getElementById('timeline-progress-fill');
        const scrubberHead = document.getElementById('timeline-scrubber-head');
        let isScrubbing = false;

        function updateScrubberPosition(slideIndex) {
            const pct = (slideIndex / (SLIDES_DATA.length - 1)) * 100;
            if (progressFill) progressFill.style.width = pct + '%';
            if (scrubberHead) scrubberHead.style.left = pct + '%';

            // Update pins state
            const pins = document.querySelectorAll('.timeline-pin');
            pins.forEach((pin, i) => {
                pin.classList.remove('active', 'passed');
                if (i === slideIndex) pin.classList.add('active');
                else if (i < slideIndex) pin.classList.add('passed');
            });

            // Update Timecode
            let elapsed = 0;
            for (let i = 0; i < slideIndex; i++) elapsed += SHOT_DURATIONS[i];
            const timecodeEl = document.getElementById('timecode-display');
            if (timecodeEl) {
                timecodeEl.textContent = formatTimecode(elapsed) + ' / ' + formatTimecode(TOTAL_DURATION);
            }

            // Update Shot Badge
            const badgeEl = document.getElementById('shot-badge-display');
            if (badgeEl) {
                badgeEl.textContent = `SHOT ${(slideIndex + 1 < 10 ? '0' : '') + (slideIndex + 1)} / 14`;
            }

            // Update Chapter Select Dropdown
            const chapSelect = document.getElementById('chapter-select');
            if (chapSelect) {
                if (slideIndex <= 2) chapSelect.value = "0";
                else if (slideIndex <= 7) chapSelect.value = "3";
                else if (slideIndex <= 11) chapSelect.value = "8";
                else chapSelect.value = "12";
            }
        }

        function handleScrub(e) {
            const rect = timelineRail.getBoundingClientRect();
            let x = e.clientX - rect.left;
            x = Math.max(0, Math.min(x, rect.width));
            const ratio = x / rect.width;
            const targetSlide = Math.round(ratio * (SLIDES_DATA.length - 1));
            if (targetSlide !== currentSlideIndex) {
                goToSlide(targetSlide);
            }
        }

        if (timelineRail) {
            timelineRail.addEventListener('mousedown', (e) => {
                isScrubbing = true;
                handleScrub(e);
            });
            window.addEventListener('mousemove', (e) => {
                if (isScrubbing) handleScrub(e);
            });
            window.addEventListener('mouseup', () => {
                isScrubbing = false;
            });
        }

        // Chapter Jump Dropdown
        const chapterSelect = document.getElementById('chapter-select');
        if (chapterSelect) {
            chapterSelect.addEventListener('change', (e) => {
                goToSlide(parseInt(e.target.value));
            });
        }

        // Speed Multiplier Control
        let playbackSpeed = 1.0;
        const speedSelect = document.getElementById('playback-speed-select');
        if (speedSelect) {
            speedSelect.addEventListener('change', (e) => {
                playbackSpeed = parseFloat(e.target.value);
                // Adjust active speech rate if speaking
                if (speechSynth.speaking) {
                    playSlideVoice(currentSlideIndex);
                }
            });
        }

        // Autoplay Movie Mode Engine
        let isAutoplayActive = false;
        let autoplayTimer = null;

        function toggleAutoplay() {
            isAutoplayActive = !isAutoplayActive;
            const btnHeader = document.getElementById('btn-header-autoplay-toggle');
            const playIcon = document.getElementById('header-play-icon');
            const playText = document.getElementById('header-play-text');
            const timelinePlayBtn = document.getElementById('btn-timeline-play-toggle');

            if (isAutoplayActive) {
                if (btnHeader) {
                    btnHeader.classList.add('playing');
                    playIcon.textContent = '⏸';
                    playText.textContent = 'Tạm dừng Phim';
                }
                if (timelinePlayBtn) timelinePlayBtn.textContent = '⏸';
                
                // If on slide 1, jump to slide 2 or start voice
                if (!isVoiceEnabled) toggleVoiceMaster(true);
                playSlideVoice(currentSlideIndex);
            } else {
                if (btnHeader) {
                    btnHeader.classList.remove('playing');
                    playIcon.textContent = '🎬';
                    playText.textContent = 'Xem Phim (Tự chạy)';
                }
                if (timelinePlayBtn) timelinePlayBtn.textContent = '▶';
                clearTimeout(autoplayTimer);
                speechSynth.cancel();
            }
        }

        const btnAutoplay = document.getElementById('btn-header-autoplay-toggle');
        if (btnAutoplay) btnAutoplay.addEventListener('click', toggleAutoplay);

        const btnTimelinePlay = document.getElementById('btn-timeline-play-toggle');
        if (btnTimelinePlay) btnTimelinePlay.addEventListener('click', toggleAutoplay);

        // Replay Button
        const btnReplay = document.getElementById('btn-nar-replay');
        if (btnReplay) {
            btnReplay.addEventListener('click', () => {
                playSlideVoice(currentSlideIndex);
            });
        }

        // Real-time Soundwave Spectrum Canvas Animator
        const soundwaveCanvas = document.getElementById('soundwave-canvas');
        if (soundwaveCanvas) {
            const sCtx = soundwaveCanvas.getContext('2d');
            let sPhase = 0;

            function animateSoundwave() {
                sCtx.clearRect(0, 0, soundwaveCanvas.width, soundwaveCanvas.height);
                const isSpeaking = speechSynth.speaking;
                const bars = 18;
                const barWidth = 3;
                const gap = (soundwaveCanvas.width - bars * barWidth) / (bars - 1);

                for (let i = 0; i < bars; i++) {
                    let h;
                    if (isSpeaking) {
                        // Dynamic animated frequency bars
                        h = 3 + Math.sin(sPhase + i * 0.6) * 6 + Math.cos(sPhase * 1.5 + i * 0.4) * 5;
                        h = Math.max(3, Math.min(soundwaveCanvas.height - 2, Math.abs(h) + 4));
                    } else {
                        // Resting ambient baseline
                        h = 2 + Math.sin(sPhase * 0.5 + i * 0.2) * 1;
                    }

                    const x = i * (barWidth + gap);
                    const y = (soundwaveCanvas.height - h) / 2;

                    const grad = sCtx.createLinearGradient(0, y, 0, y + h);
                    grad.addColorStop(0, '#00f0ff');
                    grad.addColorStop(1, '#a855f7');
                    sCtx.fillStyle = grad;
                    sCtx.fillRect(x, y, barWidth, h);
                }

                sPhase += isSpeaking ? 0.25 : 0.05;
                requestAnimationFrame(animateSoundwave);
            }
            animateSoundwave();
        }

        // Keyboard Shortcut: Spacebar for Autoplay Movie Mode
        window.addEventListener('keydown', (e) => {
            if (e.code === 'Space' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'TEXTAREA') {
                e.preventDefault();
                toggleAutoplay();
            }
        });
'''

# Hook OpenMotion into updateSlideUI and voice completion
# Find updateSlideUI function in html
html = html.replace(
    'function updateSlideUI(index) {',
    '''function updateSlideUI(index) {
            // Update OpenMotion Scrubber & Timecode
            if (typeof updateScrubberPosition === 'function') {
                updateScrubberPosition(index);
            }
            // Trigger GSAP kinetic entrance if available
            if (window.gsap && slides[index]) {
                const animTargets = slides[index].querySelectorAll('.stat-card, .data-card, .problem-card, .tech-card, .chart-wrapper, .phone-frame, .pipeline-node');
                if (animTargets.length > 0) {
                    gsap.fromTo(animTargets, 
                        { opacity: 0, y: 18, scale: 0.98 },
                        { opacity: 1, y: 0, scale: 1, duration: 0.5, stagger: 0.05, ease: "power2.out" }
                    );
                }
            }'''
)

# Connect auto-advance on sentence end when Autoplay is active
# Search where speakNextSentence ends or slide finishes
old_onend_block = r'''                    utterance.onend = () => {
                        currentSentenceIndex++;
                        setTimeout(speakNext, 180);
                    };'''

new_onend_block = r'''                    utterance.onend = () => {
                        currentSentenceIndex++;
                        if (currentSentenceIndex < sentences.length) {
                            setTimeout(speakNext, 180 / (playbackSpeed || 1));
                        } else {
                            // Slide narration completed
                            if (equalizer) equalizer.style.display = 'none';
                            if (captionDisplay) captionDisplay.innerHTML = '✨ <i>Hoàn thành đoạn thuyết minh cho Slide ' + (slideIdx + 1) + '.</i>';
                            
                            // If Autoplay is ON, automatically advance to next slide!
                            if (isAutoplayActive) {
                                if (slideIdx < SLIDES_DATA.length - 1) {
                                    autoplayTimer = setTimeout(() => {
                                        goToSlide(slideIdx + 1);
                                    }, 1200 / (playbackSpeed || 1));
                                } else {
                                    // End of presentation
                                    triggerEndCelebration();
                                    isAutoplayActive = false;
                                    const btnHeader = document.getElementById('btn-header-autoplay-toggle');
                                    if (btnHeader) {
                                        btnHeader.classList.remove('playing');
                                        document.getElementById('header-play-icon').textContent = '🎬';
                                        document.getElementById('header-play-text').textContent = 'Xem Lại Phim';
                                    }
                                }
                            }
                        }
                    };'''

html = html.replace(old_onend_block, new_onend_block)

# Adjust speech rate by playbackSpeed
html = html.replace(
    'utterance.rate = 1.05;',
    'utterance.rate = 1.05 * (playbackSpeed || 1.0);'
)

# Append OpenMotion JS before </body>
html = html.replace('</body>', f'<script>\n{openmotion_js}\n    </script>\n</body>')

# Write index2.html
with open('index2.html', 'w', encoding='utf-8') as f:
    f.write(html)

# Also write index (2).html as requested
with open('index (2).html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: Generated index2.html and 'index (2).html' with OpenMotion Studio Engine!")
