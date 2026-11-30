# -*- coding: utf-8 -*-
"""
Builder script to generate index.html (Version 3.0)
Major Updates:
1. Natural Vietnamese Voice Synthesis Engine:
   - Phonetic pronunciation mapping for foreign & technical terms (DeepETA, Surge Pricing, MLOps, Random Forest, etc.)
   - Punctuation-aware sentence-by-sentence pacing with natural breathing pauses (180ms)
   - Voice Model Selector: supports Microsoft HoaiMy (Natural), Microsoft NamMinh (Natural), Google Tieng Viet, etc.
   - Prominent Voice ON/OFF Toggle Button on Header + Narrator Dock + Keyboard shortcut (V)
2. Chartification of all comparison sections:
   - Slide 7: Chart.js Line Chart comparing Symmetric MAE vs Asymmetric Huber Loss (DeepETA)
   - Slide 10: Chart.js Grouped Bar Chart comparing Accuracy, Precision, Recall, F1 (Random Forest vs Baseline)
   - Slide 11: Chart.js Horizontal Bar Chart (960 Grid Units vs 7 Clusters) + Cluster Doughnut Chart
   - Slide 12: Chart.js Bar Chart comparing Robust Z-Score vs Isolation Forest
   - Slide 13: Chart.js Radar Chart comparing Traditional vs AI across all 4 operational domains
3. Typography: Be Vietnam Pro with full Vietnamese accent support
4. Instructor: 'Giáo viên: Nguyễn Ngọc Dung'
"""

import os

html_template = r'''<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ứng dụng AI & Khai phá dữ liệu trong Hoạt động Kinh doanh của Uber</title>
    
    <!-- Google Fonts: Be Vietnam Pro (Official for Vietnamese), Outfit, JetBrains Mono -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400;1,600&family=JetBrains+Mono:wght@400;500;700&family=Outfit:wght@600;700;800;900&display=swap" rel="stylesheet">
    
    <!-- External Libraries via CDN -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js"></script>

    <style>
        :root {
            --bg-dark: #06080e;
            --bg-card: rgba(11, 17, 32, 0.78);
            --bg-card-hover: rgba(17, 26, 48, 0.92);
            --border-card: rgba(255, 255, 255, 0.08);
            --border-glow: rgba(0, 240, 255, 0.4);
            --cyan: #00f0ff;
            --cyan-glow: rgba(0, 240, 255, 0.45);
            --uber-green: #00e676;
            --purple: #a855f7;
            --surge-pink: #ff0055;
            --amber: #ffb800;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --text-dim: #64748b;
            --font-body: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            --font-display: 'Outfit', 'Be Vietnam Pro', sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            user-select: none;
        }

        body, html {
            width: 100%;
            height: 100%;
            overflow: hidden;
            background-color: var(--bg-dark);
            color: var(--text-main);
            font-family: var(--font-body);
            -webkit-font-smoothing: antialiased;
            line-height: 1.55;
        }

        /* 3D WebGL Canvas Layer */
        #webgl-canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: 1;
            pointer-events: none;
        }

        /* Atmospheric Overlays */
        .vignette-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 2;
            pointer-events: none;
            background: radial-gradient(circle at center, transparent 35%, rgba(6, 8, 14, 0.85) 100%);
        }

        .grid-lines-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 2;
            pointer-events: none;
            background-image: linear-gradient(rgba(0, 240, 255, 0.02) 1px, transparent 1px),
                              linear-gradient(90deg, rgba(0, 240, 255, 0.02) 1px, transparent 1px);
            background-size: 48px 48px;
        }

        /* Top HUD Header */
        .top-hud {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 60px;
            padding: 0 28px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            z-index: 30;
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            background: rgba(6, 8, 14, 0.7);
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        }

        .brand-badge {
            display: flex;
            align-items: center;
            gap: 12px;
            font-family: var(--font-display);
            font-weight: 800;
            letter-spacing: -0.5px;
            font-size: 1.15rem;
        }

        .brand-logo-icon {
            width: 32px;
            height: 32px;
            background: linear-gradient(135deg, #00f0ff, #0051ff);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 0 16px var(--cyan-glow);
            font-size: 0.95rem;
            color: #000;
            font-weight: 900;
        }

        .header-meta {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .slide-breadcrumb {
            font-size: 0.8rem;
            color: var(--cyan);
            font-weight: 600;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            font-family: var(--font-mono);
        }

        /* Prominent Voice Master Toggle Button in Header */
        .voice-master-btn {
            background: rgba(0, 240, 255, 0.12);
            border: 1px solid var(--cyan);
            color: var(--cyan);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.78rem;
            font-weight: 700;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
            transition: all 0.25s ease;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.2);
        }

        .voice-master-btn:hover {
            background: var(--cyan);
            color: #000;
            box-shadow: 0 0 18px var(--cyan);
            transform: translateY(-1px);
        }

        .voice-master-btn.muted {
            background: rgba(255, 255, 255, 0.06);
            border-color: rgba(255, 255, 255, 0.2);
            color: var(--text-dim);
            box-shadow: none;
        }

        /* Top Progress Bar */
        .progress-bar-container {
            position: fixed;
            top: 60px;
            left: 0;
            width: 100%;
            height: 3px;
            background: rgba(255, 255, 255, 0.05);
            z-index: 31;
        }

        .progress-bar-fill {
            height: 100%;
            width: 7.14%;
            background: linear-gradient(90deg, var(--cyan), var(--purple), var(--uber-green));
            box-shadow: 0 0 10px var(--cyan);
            transition: width 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* Voice Narrator Subtitle / Floating Caption Dock */
        .narrator-bar {
            position: fixed;
            bottom: 64px;
            left: 50%;
            transform: translateX(-50%);
            width: 92%;
            max-width: 980px;
            background: rgba(10, 15, 28, 0.94);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(0, 240, 255, 0.3);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7), 0 0 15px rgba(0, 240, 255, 0.15);
            border-radius: 30px;
            padding: 8px 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
            z-index: 25;
            transition: all 0.3s ease;
        }

        .narrator-bar.muted {
            opacity: 0.5;
            border-color: rgba(255, 255, 255, 0.15);
        }

        .narrator-bar:hover {
            opacity: 1;
        }

        .narrator-left {
            display: flex;
            align-items: center;
            gap: 12px;
            flex: 1;
            overflow: hidden;
        }

        .equalizer-anim {
            display: flex;
            align-items: flex-end;
            gap: 3px;
            height: 16px;
            width: 18px;
        }

        .eq-bar {
            width: 3px;
            background: var(--cyan);
            border-radius: 1px;
            animation: eq-bounce 1s infinite ease-in-out;
        }

        .eq-bar:nth-child(1) { height: 40%; animation-delay: 0.1s; }
        .eq-bar:nth-child(2) { height: 80%; animation-delay: 0.3s; }
        .eq-bar:nth-child(3) { height: 60%; animation-delay: 0.2s; }
        .eq-bar:nth-child(4) { height: 100%; animation-delay: 0.4s; }

        .narrator-bar.paused .eq-bar, .narrator-bar.muted .eq-bar {
            animation-play-state: paused;
            height: 20% !important;
            background: #64748b;
        }

        @keyframes eq-bounce {
            0%, 100% { height: 25%; }
            50% { height: 100%; }
        }

        .caption-text {
            font-size: 0.84rem;
            color: #f1f5f9;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            font-weight: 500;
        }

        .narrator-controls {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .voice-select-box {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            color: #fff;
            padding: 4px 8px;
            border-radius: 12px;
            font-size: 0.72rem;
            font-family: var(--font-body);
            cursor: pointer;
            outline: none;
            max-width: 160px;
        }

        .voice-select-box option {
            background: #0d1527;
            color: #fff;
        }

        .nar-btn {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            color: #fff;
            padding: 4px 10px;
            border-radius: 14px;
            font-size: 0.72rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 4px;
            transition: all 0.2s ease;
            white-space: nowrap;
        }

        .nar-btn:hover {
            background: rgba(0, 240, 255, 0.2);
            border-color: var(--cyan);
            color: var(--cyan);
        }

        /* Slide Main Viewport */
        #slides-viewport {
            position: fixed;
            top: 63px;
            left: 0;
            width: 100vw;
            height: calc(100vh - 63px - 56px);
            z-index: 10;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 12px 36px;
            pointer-events: none;
        }

        .slide {
            position: absolute;
            width: 100%;
            max-width: 1260px;
            height: 100%;
            max-height: 820px;
            opacity: 0;
            visibility: hidden;
            transform: translateY(24px) scale(0.975);
            transition: opacity 0.5s cubic-bezier(0.16, 1, 0.3, 1), 
                        transform 0.5s cubic-bezier(0.16, 1, 0.3, 1),
                        visibility 0.5s;
            pointer-events: auto;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .slide.active {
            opacity: 1;
            visibility: visible;
            transform: translateY(0) scale(1);
        }

        /* Glassmorphism Card Containers */
        .glass-panel {
            background: var(--bg-card);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid var(--border-card);
            border-radius: 18px;
            padding: 24px 28px;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7),
                        inset 0 1px 1px rgba(255, 255, 255, 0.1);
            position: relative;
            max-height: calc(100vh - 145px);
            overflow-y: auto;
        }

        .glass-panel::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(0, 240, 255, 0.4), transparent);
        }

        /* Typography & Badges */
        .section-tag {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.72rem;
            font-weight: 700;
            font-family: var(--font-mono);
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin-bottom: 6px;
            background: rgba(0, 240, 255, 0.08);
            border: 1px solid rgba(0, 240, 255, 0.22);
            color: var(--cyan);
        }

        .slide-title {
            font-family: var(--font-display);
            font-size: 1.95rem;
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.5px;
            margin-bottom: 4px;
            background: linear-gradient(135deg, #ffffff 40%, #cbd5e1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .slide-subtitle {
            font-size: 0.9rem;
            color: var(--text-muted);
            margin-bottom: 12px;
            line-height: 1.45;
        }

        /* Bento Grid Layouts */
        .bento-grid {
            display: grid;
            gap: 12px;
        }

        .grid-cols-2 { grid-template-columns: repeat(2, 1fr); }
        .grid-cols-3 { grid-template-columns: repeat(3, 1fr); }
        .grid-cols-4 { grid-template-columns: repeat(4, 1fr); }

        .bento-card {
            background: rgba(16, 24, 44, 0.65);
            border: 1px solid rgba(255, 255, 255, 0.07);
            border-radius: 12px;
            padding: 12px 16px;
            transition: all 0.25s ease;
            position: relative;
        }

        .bento-card:hover {
            background: var(--bg-card-hover);
            border-color: var(--border-glow);
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(0, 240, 255, 0.08);
        }

        .card-icon {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 6px;
            font-size: 1.1rem;
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .card-title {
            font-family: var(--font-display);
            font-size: 0.98rem;
            font-weight: 700;
            color: #fff;
            margin-bottom: 3px;
        }

        .card-desc {
            font-size: 0.82rem;
            color: var(--text-muted);
            line-height: 1.5;
        }

        /* Interactive Simulator Components */
        .simulator-slider {
            width: 100%;
            accent-color: var(--surge-pink);
            height: 6px;
            cursor: pointer;
        }

        .surge-badge {
            font-family: var(--font-mono);
            font-size: 1.4rem;
            font-weight: 800;
            color: var(--surge-pink);
            text-shadow: 0 0 12px rgba(255, 0, 85, 0.6);
        }

        /* Key Highlights Box */
        .speaker-highlight-box {
            margin-top: 12px;
            padding: 8px 14px;
            background: linear-gradient(90deg, rgba(0, 240, 255, 0.07), rgba(168, 85, 247, 0.04));
            border-left: 3px solid var(--cyan);
            border-radius: 0 8px 8px 0;
            font-size: 0.78rem;
            color: #e2e8f0;
            display: flex;
            align-items: center;
            gap: 10px;
            line-height: 1.45;
        }

        .speaker-highlight-box strong {
            color: var(--cyan);
            font-family: var(--font-mono);
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            white-space: nowrap;
        }

        /* Metric Counters */
        .stat-value {
            font-family: var(--font-mono);
            font-size: 1.8rem;
            font-weight: 700;
            color: var(--cyan);
            line-height: 1.1;
            margin-bottom: 2px;
        }

        .stat-label {
            font-size: 0.72rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        /* Continuous Animations */
        .flow-line {
            stroke-dasharray: 6, 6;
            animation: flow-dash 1.2s linear infinite;
        }

        @keyframes flow-dash {
            to { stroke-dashoffset: -24; }
        }

        .pulse-beacon {
            animation: beacon-ping 2s cubic-bezier(0, 0, 0.2, 1) infinite;
        }

        @keyframes beacon-ping {
            0% { transform: scale(1); opacity: 0.8; }
            75%, 100% { transform: scale(2.2); opacity: 0; }
        }

        .pulse-dot {
            width: 6px;
            height: 6px;
            background-color: var(--uber-green);
            border-radius: 50%;
            box-shadow: 0 0 8px var(--uber-green);
            animation: pulse-glow 1.5s infinite;
        }

        @keyframes pulse-glow {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.35; transform: scale(1.4); }
        }

        /* Bottom Control Dock */
        .bottom-dock {
            position: fixed;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 56px;
            padding: 0 28px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            z-index: 30;
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            background: rgba(6, 8, 14, 0.75);
            border-top: 1px solid rgba(255, 255, 255, 0.06);
        }

        .slide-counter {
            font-family: var(--font-mono);
            font-size: 0.88rem;
            font-weight: 700;
            color: #fff;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .slide-counter span {
            color: var(--text-dim);
        }

        .nav-btn-group {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .hud-btn {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.1);
            color: #fff;
            padding: 7px 14px;
            border-radius: 8px;
            font-size: 0.78rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
            transition: all 0.2s ease;
        }

        .hud-btn:hover {
            background: rgba(0, 240, 255, 0.15);
            border-color: var(--cyan);
            color: var(--cyan);
            transform: translateY(-1px);
        }

        .hud-btn.primary {
            background: linear-gradient(135deg, #00f0ff, #0066ff);
            color: #000;
            font-weight: 700;
            border: none;
            box-shadow: 0 0 14px rgba(0, 240, 255, 0.3);
        }

        .hud-btn.primary:hover {
            box-shadow: 0 0 22px rgba(0, 240, 255, 0.6);
            transform: translateY(-1px);
            color: #000;
        }

        /* Right Dot Indicator */
        .right-dots-nav {
            position: fixed;
            right: 20px;
            top: 50%;
            transform: translateY(-50%);
            display: flex;
            flex-direction: column;
            gap: 9px;
            z-index: 30;
        }

        .dot-nav-item {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.22);
            cursor: pointer;
            transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
        }

        .dot-nav-item:hover, .dot-nav-item.active {
            background: var(--cyan);
            box-shadow: 0 0 8px var(--cyan);
            transform: scale(1.6);
        }

        .dot-tooltip {
            position: absolute;
            right: 18px;
            top: 50%;
            transform: translateY(-50%) translateX(8px);
            background: rgba(11, 17, 32, 0.95);
            border: 1px solid var(--border-glow);
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 0.7rem;
            white-space: nowrap;
            color: #fff;
            opacity: 0;
            pointer-events: none;
            transition: all 0.2s ease;
            font-family: var(--font-mono);
        }

        .dot-nav-item:hover .dot-tooltip {
            opacity: 1;
            transform: translateY(-50%) translateX(0);
        }

        /* Presenter Notes Modal Drawer */
        #notes-drawer {
            position: fixed;
            bottom: 56px;
            right: 28px;
            width: 420px;
            max-height: 440px;
            background: rgba(10, 15, 28, 0.96);
            backdrop-filter: blur(25px);
            border: 1px solid var(--cyan);
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.8), 0 0 20px rgba(0, 240, 255, 0.2);
            border-radius: 14px 14px 0 0;
            padding: 20px;
            z-index: 40;
            transform: translateY(110%);
            transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
            overflow-y: auto;
        }

        #notes-drawer.open {
            transform: translateY(0);
        }

        .notes-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }

        .notes-title {
            font-size: 0.82rem;
            color: var(--cyan);
            font-family: var(--font-mono);
            font-weight: 700;
            text-transform: uppercase;
        }

        .notes-body {
            font-size: 0.84rem;
            line-height: 1.55;
            color: #e2e8f0;
        }

        /* Table of Contents Drawer */
        #toc-drawer {
            position: fixed;
            top: 60px;
            left: 0;
            width: 360px;
            height: calc(100vh - 60px - 56px);
            background: rgba(10, 15, 28, 0.96);
            backdrop-filter: blur(25px);
            border-right: 1px solid rgba(255, 255, 255, 0.1);
            z-index: 40;
            transform: translateX(-100%);
            transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
            padding: 20px;
            overflow-y: auto;
        }

        #toc-drawer.open {
            transform: translateX(0);
        }

        .toc-item {
            padding: 9px 12px;
            border-radius: 6px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: 0.82rem;
            color: var(--text-muted);
            margin-bottom: 4px;
            transition: all 0.2s ease;
        }

        .toc-item:hover, .toc-item.active {
            background: rgba(0, 240, 255, 0.12);
            color: #fff;
            border-left: 3px solid var(--cyan);
        }

        .toc-item .part-tag {
            font-size: 0.65rem;
            font-family: var(--font-mono);
            color: var(--cyan);
        }

        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 5px;
            height: 5px;
        }
        ::-webkit-scrollbar-track {
            background: rgba(0, 0, 0, 0.2);
        }
        ::-webkit-scrollbar-thumb {
            background: rgba(255, 255, 255, 0.15);
            border-radius: 3px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: var(--cyan);
        }
    </style>
</head>
<body>

    <!-- 3D WebGL Canvas Layer -->
    <canvas id="webgl-canvas"></canvas>
    
    <!-- Atmospheric Overlays -->
    <div class="vignette-overlay"></div>
    <div class="grid-lines-overlay"></div>

    <!-- Top HUD Navigation Bar -->
    <header class="top-hud">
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
    </header>

    <!-- Top Progress Bar -->
    <div class="progress-bar-container">
        <div class="progress-bar-fill" id="progress-bar"></div>
    </div>

    <!-- Voice Narrator Subtitle / Floating Caption Dock -->
    <div class="narrator-bar" id="narrator-dock">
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
                <span id="nar-icon">⏸️</span> <span id="nar-state-label">Tạm dừng</span>
            </button>
            <button class="nar-btn" id="btn-nar-replay" title="Đọc lại nội dung slide này">
                🔄 Đọc lại
            </button>
            <button class="nar-btn" id="btn-nar-speed" title="Chỉnh tốc độ đọc">
                1.0x
            </button>
        </div>
    </div>

    <!-- Main Slides Viewport -->
    <main id="slides-viewport">

        <!-- ================= SLIDE 1: TRANG BÌA ================= -->
        <section class="slide active" id="slide-0" data-part="PHẦN 1 • GIỚI THIỆU BÀI TOÁN">
            <div class="glass-panel" style="max-width: 960px; margin: 0 auto; text-align: center; padding: 36px 32px;">
                <div class="section-tag">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>
                    Học phần: Khai phá dữ liệu • Giáo viên: Nguyễn Ngọc Dung
                </div>
                
                <h1 class="slide-title" style="font-size: 2.35rem; margin-top: 8px; margin-bottom: 12px;">
                    Ứng dụng Trí tuệ Nhân tạo (AI) & Khai phá Dữ liệu<br>
                    <span style="background: linear-gradient(90deg, #00f0ff, #00e676); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">trong Hoạt động Kinh doanh của Uber</span>
                </h1>
                
                <p class="slide-subtitle" style="font-size: 0.95rem; max-width: 760px; margin: 0 auto 24px auto; color: #cbd5e1;">
                    Phân tích nền tảng Machine Learning Michelangelo, các kiến trúc DeepETA, Dynamic Surge Pricing và Thực nghiệm đối chuẩn trên bộ dữ liệu 9+ triệu bản ghi NYC TLC.
                </p>

                <div class="bento-grid grid-cols-4" style="text-align: left; margin-bottom: 20px;">
                    <div class="bento-card" style="padding: 12px 14px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">A51949</div>
                        <div style="font-weight: 700; font-size: 0.9rem;">Lê Đức Trọng</div>
                        <div style="font-size: 0.72rem; color: var(--text-dim);">Thành viên nhóm</div>
                    </div>
                    <div class="bento-card" style="padding: 12px 14px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">A51324</div>
                        <div style="font-weight: 700; font-size: 0.9rem;">Mai Đức Anh</div>
                        <div style="font-size: 0.72rem; color: var(--text-dim);">Thành viên nhóm</div>
                    </div>
                    <div class="bento-card" style="padding: 12px 14px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">A51349</div>
                        <div style="font-weight: 700; font-size: 0.9rem;">Phùng Hữu Hoàng</div>
                        <div style="font-size: 0.72rem; color: var(--text-dim);">Thành viên nhóm</div>
                    </div>
                    <div class="bento-card" style="padding: 12px 14px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">A51635</div>
                        <div style="font-weight: 700; font-size: 0.9rem;">Nguyễn Dũng Tiến</div>
                        <div style="font-size: 0.72rem; color: var(--text-dim);">Thành viên nhóm</div>
                    </div>
                </div>

                <div style="display: inline-flex; align-items: center; gap: 8px; background: rgba(0, 240, 255, 0.08); padding: 6px 18px; border-radius: 24px; border: 1px solid rgba(0, 240, 255, 0.2); font-size: 0.76rem; color: var(--cyan);">
                    <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                    Trải nghiệm điện ảnh 3D WebGL • Tự động thuyết minh Voice tiếng Việt chuẩn ngắt nghỉ từ Slide 2
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 2: TỔNG QUAN DOANH NGHIỆP ================= -->
        <section class="slide" id="slide-1" data-part="PHẦN 1 • GIỚI THIỆU DOANH NGHIỆP">
            <div class="glass-panel">
                <div class="section-tag">Slide 02 • Giới thiệu Doanh nghiệp</div>
                <h2 class="slide-title">Uber – Nền tảng Công nghệ Kết nối Cung Cầu</h2>
                <p class="slide-subtitle">Không chỉ là ứng dụng gọi xe, Uber là siêu nền tảng vận hành tự động dựa trên dòng chảy dữ liệu thời gian thực.</p>

                <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 18px; align-items: center;">
                    <!-- ANIMATED UBER APP MOCKUP -->
                    <div class="bento-card" style="background: rgba(10, 15, 26, 0.85); border: 1px solid rgba(0,240,255,0.25); padding: 14px; position: relative; overflow: hidden;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                            <div style="font-family: var(--font-mono); font-size: 0.72rem; color: var(--cyan); display: flex; align-items: center; gap: 6px;">
                                <span class="pulse-dot"></span> LIVE RIDE MATCHING MOCKUP
                            </div>
                            <span style="font-size: 0.7rem; background: rgba(0,230,118,0.15); color: var(--uber-green); padding: 2px 6px; border-radius: 4px;">ETA: 2 MIN</span>
                        </div>

                        <!-- SVG Animated Map -->
                        <div style="height: 180px; width: 100%; background: #080c16; border-radius: 8px; position: relative; overflow: hidden; border: 1px solid rgba(255,255,255,0.06);">
                            <svg width="100%" height="100%" viewBox="0 0 400 180" preserveAspectRatio="none">
                                <path d="M0,40 L400,40 M0,90 L400,90 M0,140 L400,140 M80,0 L80,180 M180,0 L180,180 M280,0 L280,180 M350,0 L350,180" stroke="rgba(255,255,255,0.05)" stroke-width="1.5" />
                                <path d="M 60,130 C 120,130 180,90 240,90 S 330,50 340,50" fill="none" stroke="var(--cyan)" stroke-width="3" stroke-linecap="round" class="flow-line" />
                                <g transform="translate(60, 130)">
                                    <circle r="14" fill="rgba(0, 240, 255, 0.2)" class="pulse-beacon" />
                                    <circle r="6" fill="var(--cyan)" />
                                    <text x="-25" y="20" fill="#fff" font-size="10" font-family="'Be Vietnam Pro'">Điểm đón</text>
                                </g>
                                <g transform="translate(340, 50)">
                                    <circle r="16" fill="rgba(0, 230, 118, 0.2)" class="pulse-beacon" />
                                    <rect x="-8" y="-6" width="16" height="12" rx="3" fill="var(--uber-green)" />
                                    <text x="-30" y="-12" fill="var(--uber-green)" font-size="10" font-weight="bold" font-family="'Be Vietnam Pro'">Tài xế đang đến</text>
                                </g>
                            </svg>
                        </div>

                        <!-- Driver Info Card -->
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 10px; background: rgba(255,255,255,0.04); padding: 8px 12px; border-radius: 8px;">
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <div style="width: 28px; height: 28px; border-radius: 50%; background: #1e293b; display: flex; align-items: center; justify-content: center; font-size: 0.8rem;">🚗</div>
                                <div>
                                    <div style="font-size: 0.82rem; font-weight: 700; color: #fff;">Nguyễn Văn A • 4.9⭐</div>
                                    <div style="font-size: 0.72rem; color: var(--text-dim);">Toyota Camry • 29A-888.88</div>
                                </div>
                            </div>
                            <div style="text-align: right;">
                                <div style="font-size: 0.9rem; font-weight: 800; color: var(--cyan); font-family: var(--font-mono);">$14.50</div>
                                <div style="font-size: 0.68rem; color: var(--uber-green);">Cân bằng Cung Cầu</div>
                            </div>
                        </div>
                    </div>

                    <!-- 3 Business Pillars -->
                    <div style="display: flex; flex-direction: column; gap: 10px;">
                        <div class="bento-card" style="padding: 10px 14px; border-left: 3px solid var(--cyan);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <h4 style="font-size: 0.9rem; color: #fff; margin: 0;">🚗 Gọi xe (Rides)</h4>
                                <span style="font-size: 0.7rem; color: var(--cyan); font-family: var(--font-mono);">10.000+ Thành phố</span>
                            </div>
                            <div style="font-size: 0.76rem; color: var(--text-muted); margin-top: 2px;">Kết nối hành khách và tài xế trong tích tắc theo thời gian thực.</div>
                        </div>

                        <div class="bento-card" style="padding: 10px 14px; border-left: 3px solid var(--uber-green);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <h4 style="font-size: 0.9rem; color: #fff; margin: 0;">🍔 Uber Eats</h4>
                                <span style="font-size: 0.7rem; color: var(--uber-green); font-family: var(--font-mono);">GenRec Transformer</span>
                            </div>
                            <div style="font-size: 0.76rem; color: var(--text-muted); margin-top: 2px;">Gợi ý nhà hàng và tối ưu luồng giao đồ ăn thông minh.</div>
                        </div>

                        <div class="bento-card" style="padding: 10px 14px; border-left: 3px solid var(--purple);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <h4 style="font-size: 0.9rem; color: #fff; margin: 0;">📦 Uber Freight</h4>
                                <span style="font-size: 0.7rem; color: var(--purple); font-family: var(--font-mono);">Logistics Số hóa</span>
                            </div>
                            <div style="font-size: 0.76rem; color: var(--text-muted); margin-top: 2px;">Khớp nối tải trọng xe chở hàng thương mại tự động.</div>
                        </div>

                        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
                            <div style="background: rgba(255,255,255,0.03); padding: 6px 10px; border-radius: 6px; font-size: 0.72rem; color: #cbd5e1;">
                                📍 <strong>Phụ thuộc GPS:</strong> Gắn liền tọa độ không gian.
                            </div>
                            <div style="background: rgba(255,255,255,0.03); padding: 6px 10px; border-radius: 6px; font-size: 0.72rem; color: #cbd5e1;">
                                ⚡ <strong>Big Data:</strong> Hàng tỷ sự kiện telematics mỗi ngày.
                            </div>
                        </div>
                    </div>
                </div>


            </div>
        </section>

        <!-- ================= SLIDE 3: NHỮNG BÀI TOÁN KINH DOANH ================= -->
        <section class="slide" id="slide-2" data-part="PHẦN 1 • BÀI TOÁN KINH DOANH">
            <div class="glass-panel">
                <div class="section-tag">Slide 03 • Thách thức Vận hành</div>
                <h2 class="slide-title">4 Bài toán Tối ưu Hóa Thị trường Hai Chiều</h2>
                <p class="slide-subtitle">Sự sống còn của nền tảng dựa trên việc giải quyết đồng thời 4 bài toán cân bằng cung cầu.</p>

                <div class="bento-grid grid-cols-2" style="gap: 14px;">
                    <div class="bento-card" style="border-left: 3px solid var(--cyan);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <div style="font-size: 1.1rem; color: var(--cyan);">📈</div>
                                <h3 class="card-title" style="margin: 0; color: var(--cyan); font-size: 0.95rem;">1. Dự báo Nhu cầu Gọi xe</h3>
                            </div>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--cyan); background: rgba(0,240,255,0.1); padding: 2px 6px; border-radius: 4px;">DEMAND FORECASTING</span>
                        </div>
                        <p class="card-desc">Uber cần biết trước <strong>khu vực nào</strong> và <strong>thời điểm nào</strong> nhu cầu tăng vọt để chủ động điều hướng xe đến đón đầu trước khi khách đặt.</p>
                    </div>

                    <div class="bento-card" style="border-left: 3px solid var(--uber-green);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <div style="font-size: 1.1rem; color: var(--uber-green);">🎯</div>
                                <h3 class="card-title" style="margin: 0; color: var(--uber-green); font-size: 0.95rem;">2. Phân bổ Nguồn cung Tài xế</h3>
                            </div>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--uber-green); background: rgba(0,230,118,0.1); padding: 2px 6px; border-radius: 4px;">SUPPLY ALLOCATION</span>
                        </div>
                        <p class="card-desc">Bố trí tài xế bao phủ đều mạng lưới. Triệt tiêu nghịch lý: <em>nơi thừa thãi xe ế ẩm, nơi khách đợi mỏi mòn không có xe</em>.</p>
                    </div>

                    <div class="bento-card" style="border-left: 3px solid var(--surge-pink);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <div style="font-size: 1.1rem; color: var(--surge-pink);">🔥</div>
                                <h3 class="card-title" style="margin: 0; color: var(--surge-pink); font-size: 0.95rem;">3. Định giá Linh hoạt (Surge Pricing)</h3>
                            </div>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--surge-pink); background: rgba(255,0,85,0.1); padding: 2px 6px; border-radius: 4px;">DYNAMIC SURGE</span>
                        </div>
                        <p class="card-desc">Tự động tăng giá khi cầu vượt cung. Vừa lọc nhu cầu chưa cấp bách, vừa tạo động lực tài chính kéo tài xế về khu vực nóng.</p>
                    </div>

                    <div class="bento-card" style="border-left: 3px solid var(--purple);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <div style="font-size: 1.1rem; color: var(--purple);">⏱️</div>
                                <h3 class="card-title" style="margin: 0; color: var(--purple); font-size: 0.95rem;">4. Dự đoán Thời gian Đến (ETA)</h3>
                            </div>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--purple); background: rgba(168,85,247,0.1); padding: 2px 6px; border-radius: 4px;">DEEP ETA</span>
                        </div>
                        <p class="card-desc">Ước tính chính xác từng giây thời gian đón và di chuyển. Lệch chỉ 1 phút sẽ làm tỷ lệ hủy chuyến tăng 15%.</p>
                    </div>
                </div>


            </div>
        </section>

        <!-- ================= SLIDE 4: DỮ LIỆU UBER THU THẬP ================= -->
        <section class="slide" id="slide-3" data-part="PHẦN 2 • DỮ LIỆU & KỸ THUẬT AI">
            <div class="glass-panel">
                <div class="section-tag">Slide 04 • Hệ sinh thái Dữ liệu</div>
                <h2 class="slide-title">Bản đồ GPS & Dữ liệu Chuyến đi Thời gian thực</h2>
                <p class="slide-subtitle">6 luồng dữ liệu liên tục nuôi dưỡng toàn bộ cỗ máy Machine Learning của Uber.</p>

                <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 16px; align-items: center;">
                    <!-- GPS Map Simulation -->
                    <div class="bento-card" style="background: rgba(8, 12, 22, 0.9); border: 1px solid rgba(0, 240, 255, 0.25); padding: 14px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                            <div style="font-family: var(--font-mono); font-size: 0.72rem; color: var(--cyan); display: flex; align-items: center; gap: 6px;">
                                <span class="pulse-dot"></span> GPS STREAMING TELEMETRY (NYC)
                            </div>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--uber-green);">LATENCY: 12ms</span>
                        </div>

                        <div style="height: 190px; width: 100%; background: #060912; border-radius: 8px; position: relative; overflow: hidden; border: 1px solid rgba(255,255,255,0.06);">
                            <svg width="100%" height="100%" viewBox="0 0 380 190">
                                <polygon points="120,40 145,25 170,40 170,70 145,85 120,70" fill="rgba(0, 240, 255, 0.05)" stroke="rgba(0, 240, 255, 0.2)" stroke-width="1" />
                                <polygon points="170,70 195,55 220,70 220,100 195,115 170,100" fill="rgba(0, 230, 118, 0.07)" stroke="rgba(0, 230, 118, 0.25)" stroke-width="1" />
                                <polygon points="70,70 95,55 120,70 120,100 95,115 70,100" fill="rgba(168, 85, 247, 0.05)" stroke="rgba(168, 85, 247, 0.2)" stroke-width="1" />
                                
                                <line x1="20" y1="95" x2="360" y2="95" stroke="rgba(255,255,255,0.12)" stroke-width="3" />
                                <line x1="145" y1="10" x2="145" y2="180" stroke="rgba(255,255,255,0.12)" stroke-width="3" />
                                <line x1="220" y1="10" x2="220" y2="180" stroke="rgba(255,255,255,0.12)" stroke-width="3" />

                                <circle cx="145" cy="70" r="4" fill="var(--cyan)" />
                                <circle cx="145" cy="70" r="10" fill="rgba(0,240,255,0.2)" class="pulse-beacon" />

                                <circle cx="220" cy="115" r="4" fill="var(--uber-green)" />
                                <circle cx="220" cy="115" r="10" fill="rgba(0,230,118,0.2)" class="pulse-beacon" />

                                <text x="14" y="24" fill="var(--cyan)" font-size="9" font-family="'JetBrains Mono'">LAT: 40.7580° N</text>
                                <text x="14" y="38" fill="var(--cyan)" font-size="9" font-family="'JetBrains Mono'">LON: 73.9855° W</text>
                                <text x="14" y="52" fill="var(--amber)" font-size="9" font-family="'JetBrains Mono'">SPEED: 32 km/h</text>
                                <text x="270" y="24" fill="var(--text-muted)" font-size="8" font-family="'JetBrains Mono'">H3 INDEX: hex-9</text>
                            </svg>
                        </div>
                    </div>

                    <!-- 6 Data Streams Cards -->
                    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: var(--cyan);">📍 Vị trí GPS</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Định vị tài xế, khách hàng & mạng lưới đường theo từng giây.</div>
                        </div>
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: var(--uber-green);">⏱️ Thời gian</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Timestamp, giờ, ngày trong tuần, tính mùa vụ (seasonality).</div>
                        </div>
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: #60a5fa;">🚗 Chuyến đi</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Điểm đón, điểm đến, lộ trình & tốc độ di chuyển thực tế.</div>
                        </div>
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: var(--amber);">👤 Đội xe Tài xế</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Số xe hoạt động, tỷ lệ nhận chuyến, trạng thái sẵn sàng.</div>
                        </div>
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: var(--surge-pink);">🚦 Giao thông</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Tốc độ đường, ùn tắc và sự cố thời gian thực.</div>
                        </div>
                        <div class="bento-card" style="padding: 10px;">
                            <div style="font-size: 0.82rem; font-weight: 700; color: var(--purple);">📱 Tương tác App</div>
                            <div style="font-size: 0.72rem; color: var(--text-muted);">Lượt mở app, tìm kiếm giá cước trước khi đặt xe.</div>
                        </div>
                    </div>
                </div>


            </div>
        </section>

        <!-- ================= SLIDE 5: QUY TRÌNH AI & MICHELANGELO ================= -->
        <section class="slide" id="slide-4" data-part="PHẦN 2 • QUY TRÌNH & HẠ TẦNG">
            <div class="glass-panel">
                <div class="section-tag">Slide 05 • Kiến trúc Michelangelo</div>
                <h2 class="slide-title">Kiến Trúc Nền Tảng Machine Learning Michelangelo</h2>
                <p class="slide-subtitle">Xương sống MLOps công nghiệp hóa toàn diện: từ Data Lake đến 15 triệu dự đoán/giây.</p>

                <!-- ARCHITECTURE FLOW -->
                <div style="background: rgba(8, 12, 24, 0.85); border: 1px solid rgba(0, 240, 255, 0.25); border-radius: 12px; padding: 14px 18px; margin-bottom: 12px;">
                    <div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; align-items: center; position: relative;">
                        <div class="bento-card" style="padding: 10px; text-align: center; border-top: 3px solid #64748b;">
                            <div style="font-size: 1.1rem;">💾</div>
                            <div style="font-weight: 700; font-size: 0.8rem; color: #fff;">1. Data Lakes</div>
                            <div style="font-size: 0.68rem; color: var(--text-muted); font-family: var(--font-mono); margin-top: 2px;">HDFS • Kafka • Hive</div>
                        </div>
                        <div class="bento-card" style="padding: 10px; text-align: center; border-top: 3px solid var(--cyan);">
                            <div style="font-size: 1.1rem;">🗄️</div>
                            <div style="font-weight: 700; font-size: 0.8rem; color: var(--cyan);">2. Feature Store</div>
                            <div style="font-size: 0.68rem; color: var(--text-muted); font-family: var(--font-mono); margin-top: 2px;">Palette (Cassandra)</div>
                        </div>
                        <div class="bento-card" style="padding: 10px; text-align: center; border-top: 3px solid var(--purple);">
                            <div style="font-size: 1.1rem;">⚙️</div>
                            <div style="font-weight: 700; font-size: 0.8rem; color: var(--purple);">3. ML Training</div>
                            <div style="font-size: 0.68rem; color: var(--text-muted); font-family: var(--font-mono); margin-top: 2px;">Horovod • Ray • Spark</div>
                        </div>
                        <div class="bento-card" style="padding: 10px; text-align: center; border-top: 3px solid var(--uber-green);">
                            <div style="font-size: 1.1rem;">⚡</div>
                            <div style="font-weight: 700; font-size: 0.8rem; color: var(--uber-green);">4. Serving (Velox)</div>
                            <div style="font-size: 0.68rem; color: var(--text-muted); font-family: var(--font-mono); margin-top: 2px;">gRPC • Low Latency</div>
                        </div>
                        <div class="bento-card" style="padding: 10px; text-align: center; border-top: 3px solid var(--surge-pink);">
                            <div style="font-size: 1.1rem;">🛡️</div>
                            <div style="font-weight: 700; font-size: 0.8rem; color: var(--surge-pink);">5. Monitoring</div>
                            <div style="font-size: 0.68rem; color: var(--text-muted); font-family: var(--font-mono); margin-top: 2px;">Drift & Rollback</div>
                        </div>
                    </div>
                    <div style="display: flex; justify-content: space-around; font-size: 0.72rem; color: var(--cyan); margin-top: 6px; font-family: var(--font-mono);">
                        <span>── Streaming Pipeline ──►</span>
                        <span>── Chuẩn hóa Feature ──►</span>
                        <span>── Huấn luyện phân tán ──►</span>
                        <span>── 15M Dự đoán/s ──►</span>
                    </div>
                </div>

                <!-- 3 Stats -->
                <div class="bento-grid grid-cols-3">
                    <div class="bento-card" style="background: rgba(0, 240, 255, 0.05); border-color: rgba(0, 240, 255, 0.2); padding: 10px 14px;">
                        <div class="stat-value">400+</div>
                        <div class="stat-label">Use-Cases ML Active</div>
                        <div style="font-size: 0.72rem; color: var(--text-muted); margin-top: 2px;">Vận hành đồng thời trên Michelangelo toàn cầu.</div>
                    </div>
                    <div class="bento-card" style="background: rgba(168, 85, 247, 0.05); border-color: rgba(168, 85, 247, 0.2); padding: 10px 14px;">
                        <div class="stat-value" style="color: var(--purple);">20.000+</div>
                        <div class="stat-label">Training Jobs / Tháng</div>
                        <div style="font-size: 0.72rem; color: var(--text-muted); margin-top: 2px;">Tái huấn luyện tự động với dữ liệu mới.</div>
                    </div>
                    <div class="bento-card" style="background: rgba(0, 230, 118, 0.05); border-color: rgba(0, 230, 118, 0.2); padding: 10px 14px;">
                        <div class="stat-value" style="color: var(--uber-green);">15.000.000</div>
                        <div class="stat-label">Dự đoán Real-time / s</div>
                        <div style="font-size: 0.72rem; color: var(--text-muted); margin-top: 2px;">Phản hồi tính bằng vài mili-giây ở giờ cao điểm.</div>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Nguồn minh chứng</strong>
                    Uber Engineering (2025): Michelangelo tích hợp cơ chế tự động kiểm tra schema, giám sát data drift và tự động rollback khi phát hiện bất thường, bảo vệ an toàn cho hệ thống sản xuất.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 6: CÁC KỸ THUẬT AI SỬ DỤNG ================= -->
        <section class="slide" id="slide-5" data-part="PHẦN 2 • CÁC KỸ THUẬT AI">
            <div class="glass-panel">
                <div class="section-tag">Slide 06 • Kỹ thuật AI & Khai phá Dữ liệu</div>
                <h2 class="slide-title">4 Trụ Cột Kỹ Thuật AI Đột Phá</h2>
                <p class="slide-subtitle">Sự kết hợp giữa học máy có giám sát, không giám sát và khai phá luật kết hợp để giải bài toán tối ưu.</p>

                <div class="bento-grid grid-cols-2" style="gap: 12px;">
                    <div class="bento-card" style="border-top: 3px solid var(--cyan);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                            <span style="font-weight: 700; font-size: 0.95rem; color: var(--cyan);">1. Phân loại (Classification)</span>
                            <span style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); background: rgba(0,240,255,0.1); padding: 2px 6px; border-radius: 4px;">Random Forest</span>
                        </div>
                        <p class="card-desc"><strong>Mục tiêu:</strong> Phân loại nhu cầu ngày tiếp theo thành 3 nhóm: <em>Thấp, Trung bình, Cao</em>. Sử dụng tổ hợp 250 cây quyết định để tránh hiện tượng quá khớp (overfitting).</p>
                    </div>

                    <div class="bento-card" style="border-top: 3px solid var(--uber-green);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                            <span style="font-weight: 700; font-size: 0.95rem; color: var(--uber-green);">2. Gom cụm (Clustering)</span>
                            <span style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--uber-green); background: rgba(0,230,118,0.1); padding: 2px 6px; border-radius: 4px;">K-Means (7 cụm)</span>
                        </div>
                        <p class="card-desc"><strong>Mục tiêu:</strong> Gom các điểm đón khách phân tán thành các cụm mật độ tự nhiên theo vị trí địa lý, thay thế hoàn toàn lưới ô cố định cứng nhắc.</p>
                    </div>

                    <div class="bento-card" style="border-top: 3px solid var(--purple);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                            <span style="font-weight: 700; font-size: 0.95rem; color: var(--purple);">3. Luật kết hợp (Association)</span>
                            <span style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--purple); background: rgba(168,85,247,0.1); padding: 2px 6px; border-radius: 4px;">Apriori</span>
                        </div>
                        <p class="card-desc"><strong>Mục tiêu:</strong> Khám phá quy luật xuất hiện đồng thời giữa khung giờ (Sáng/Chiều/Tối) và cụm khu vực trọng điểm với chỉ số Lift > 1.</p>
                    </div>

                    <div class="bento-card" style="border-top: 3px solid var(--surge-pink);">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                            <span style="font-weight: 700; font-size: 0.95rem; color: var(--surge-pink);">4. Phát hiện bất thường (Anomaly)</span>
                            <span style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--surge-pink); background: rgba(255,0,85,0.1); padding: 2px 6px; border-radius: 4px;">Isolation Forest</span>
                        </div>
                        <p class="card-desc"><strong>Mục tiêu:</strong> Cô lập các điểm dữ liệu dị biệt đa chiều để phát hiện ngày có biến động đột biến, thời tiết xấu hoặc cảnh báo gian lận đặt xe ảo.</p>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Lưu ý học thuật</strong>
                    Đây là bộ kỹ thuật nhóm đề xuất để nghiên cứu dữ liệu Uber. Trong hệ thống thương mại, Uber ứng dụng các nguyên lý tương đương: Demand Forecasting, phân vùng lục giác H3, và Fraud Anomaly Detection.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 7: ỨNG DỤNG AI THỰC TẾ & SO SÁNH HÀM MẤT MÁT ================= -->
        <section class="slide" id="slide-6" data-part="PHẦN 2 • ỨNG DỤNG THỰC TẾ">
            <div class="glass-panel">
                <div class="section-tag">Slide 07 • DeepETA & Matching Engine</div>
                <h2 class="slide-title">Ứng Dụng Thực Tế: DeepETA & Ghép Cặp Tối Ưu</h2>
                <p class="slide-subtitle">Các mạng nơ-ron sâu và thuật toán đồ thị vận hành trực tiếp hàng triệu chuyến xe.</p>

                <!-- BIỂU ĐỒ SO SÁNH HÀM MẤT MÁT & SURGE PRICING DEMO -->
                <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 14px; margin-bottom: 10px;">
                    
                    <!-- BIỂU ĐỒ SO SÁNH 1: Symmetric MAE vs Asymmetric Huber Loss (Chart.js) -->
                    <div class="bento-card" style="background: rgba(8, 12, 22, 0.9); padding: 12px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <span style="font-weight: 700; font-size: 0.85rem; color: var(--cyan);">📊 So sánh Hàm Mất Mát ETA (Loss Functions)</span>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--uber-green);">O(1) HASH LOOKUP</span>
                        </div>
                        <div style="height: 150px; position: relative;">
                            <canvas id="chart-loss-comparison"></canvas>
                        </div>
                        <div style="font-size: 0.72rem; color: var(--text-dim); margin-top: 4px; text-align: center;">
                            Hàm Asymmetric phạt nặng khi đến muộn (lệch dương) để đảm bảo độ tin cậy trải nghiệm khách hàng.
                        </div>
                    </div>

                    <!-- Interactive Surge Pricing Simulator -->
                    <div class="bento-card" style="background: rgba(255, 0, 85, 0.06); border-color: rgba(255, 0, 85, 0.25); padding: 12px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                            <span style="font-weight: 700; font-size: 0.88rem; color: var(--surge-pink);">🔥 Surge Pricing Demo</span>
                            <span class="surge-badge" id="surge-val-display">1.8x</span>
                        </div>
                        <div style="font-size: 0.72rem; color: var(--text-muted); margin-bottom: 6px;">Kéo thanh trượt để thử nghiệm cân bằng cung cầu:</div>
                        <input type="range" min="1.0" max="3.5" step="0.1" value="1.8" class="simulator-slider" id="surge-slider">
                        <div style="display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 0.68rem; color: var(--text-dim); margin-top: 2px;">
                            <span>1.0x (Chuẩn)</span>
                            <span>3.5x (Đột biến)</span>
                        </div>
                        <div style="margin-top: 6px; padding: 6px; background: rgba(0,0,0,0.3); border-radius: 6px; font-size: 0.72rem;" id="surge-impact-text">
                            Tài xế online: <strong style="color: var(--uber-green);">+28%</strong> | Nhu cầu: <strong style="color: var(--surge-pink);">-18%</strong>
                        </div>
                    </div>
                </div>

                <div class="bento-grid grid-cols-2">
                    <div class="bento-card" style="padding: 10px 14px;">
                        <h4 style="font-weight: 700; color: #fff; font-size: 0.85rem; margin-bottom: 2px;">🔄 Bipartite Matching (Ghép cặp tối ưu)</h4>
                        <p class="card-desc">Tối ưu hóa đa biến: vị trí, khoảng cách, điểm đến, điều kiện giao thông để giảm tổng thời gian chờ cả mạng lưới.</p>
                    </div>
                    <div class="bento-card" style="padding: 10px 14px;">
                        <h4 style="font-weight: 700; color: #fff; font-size: 0.85rem; margin-bottom: 2px;">🍔 Uber Eats: GenRec & Transformers</h4>
                        <p class="card-desc">Generative Recommender tiếp cận listwise, giảm độ phức tạp tính toán xuống còn <strong>1/T</strong> so với mô hình DLRM trước đây.</p>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Nguồn chính thức</strong>
                    Uber Engineering Blog (DeepETA, Surge Pricing, Uber Eats Recommendation, Traffic Forecasting and Bipartite Matching algorithms).
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 8: LỊCH SỬ TIẾN HÓA ML ================= -->
        <section class="slide" id="slide-7" data-part="PHẦN 2 • TIẾN HÓA HẠ TẦNG">
            <div class="glass-panel">
                <div class="section-tag">Slide 08 • Dòng thời gian Phát triển</div>
                <h2 class="slide-title">Lịch Sử Tiến Hóa Michelangelo (2016 – 2023 / 2025)</h2>
                <p class="slide-subtitle">Hành trình chuyển mình từ thuật toán thủ công thành nền tảng ML Mesh quy mô toàn cầu.</p>

                <!-- ANIMATED TIMELINE ROADMAP -->
                <div style="display: flex; gap: 10px; margin-bottom: 16px;">
                    <div class="bento-card" style="flex: 1; border-top: 3px solid #64748b; padding: 10px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">2016</div>
                        <h3 class="card-title" style="font-size: 0.88rem;">Ra Mắt Nền Tảng</h3>
                        <p class="card-desc">Michelangelo 1.0 ra mắt, chuẩn hóa toàn bộ vòng đời huấn luyện và triển khai ML cho Uber.</p>
                    </div>

                    <div class="bento-card" style="flex: 1; border-top: 3px solid #0284c7; padding: 10px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--cyan); margin-bottom: 2px;">2017 – 2018</div>
                        <h3 class="card-title" style="font-size: 0.88rem;">Scaling & Horovod</h3>
                        <p class="card-desc">Phát triển Horovod huấn luyện phân tán. LSTM dự báo nhu cầu cực đoan (+14.09% SMAPE).</p>
                    </div>

                    <div class="bento-card" style="flex: 1; border-top: 3px solid var(--purple); padding: 10px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--purple); margin-bottom: 2px;">2019 – 2021</div>
                        <h3 class="card-title" style="font-size: 0.88rem;">Feature Store Palette</h3>
                        <p class="card-desc">Chuẩn hóa Palette Feature Store. Chuyển dịch mạnh mẽ các dự án trọng điểm sang Deep Learning.</p>
                    </div>

                    <div class="bento-card" style="flex: 1.1; border-top: 3px solid var(--uber-green); background: rgba(0, 230, 118, 0.05); padding: 10px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--uber-green); margin-bottom: 2px;">2022 – 2023</div>
                        <h3 class="card-title" style="font-size: 0.88rem; color: var(--uber-green);">Michelangelo 2.0</h3>
                        <p class="card-desc">Hiện đại hóa nền tảng bằng Ray, PyTorch & Kubernetes ML Mesh. Tỷ lệ Deep Learning >60%.</p>
                    </div>

                    <div class="bento-card" style="flex: 1; border-top: 3px solid var(--surge-pink); padding: 10px;">
                        <div style="font-family: var(--font-mono); font-size: 0.7rem; color: var(--surge-pink); margin-bottom: 2px;">2024 – 2025</div>
                        <h3 class="card-title" style="font-size: 0.88rem;">Triton & XAI</h3>
                        <p class="card-desc">Tích hợp Triton Server & Integrated Gradients giải thích mô hình deep learning quy mô lớn.</p>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Bài học tiến hóa</strong>
                    Sức mạnh của Uber nằm ở năng lực MLOps công nghiệp hóa: cho phép hàng trăm kỹ sư đưa mô hình từ ý tưởng lên phục vụ hàng triệu người dùng trong vài ngày an toàn tuyệt đối.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 9: BỘ DỮ LIỆU THỰC NGHIỆM ================= -->
        <section class="slide" id="slide-8" data-part="PHẦN 3 • THỰC NGHIỆM COLAB">
            <div class="glass-panel">
                <div class="section-tag">Slide 09 • Dữ liệu Nghiên cứu</div>
                <h2 class="slide-title">Bộ Dữ Liệu Thực Nghiệm: 9+ Triệu Bản Ghi NYC</h2>
                <p class="slide-subtitle">Thu thập từ NYC Taxi & Limousine Commission qua FiveThirtyEight FOIL Request.</p>

                <div class="bento-grid grid-cols-3" style="margin-bottom: 12px;">
                    <div class="bento-card">
                        <div class="stat-value">9.050.298</div>
                        <div class="stat-label">Lượt Pickup Thực Tế</div>
                        <div style="font-size: 0.74rem; color: var(--text-muted); margin-top: 2px;">Tổng hợp từ 12 tệp dữ liệu thô bao quát toàn bộ New York City.</div>
                    </div>
                    <div class="bento-card">
                        <div class="stat-value" style="color: var(--purple);">04 – 09/2014</div>
                        <div class="stat-label">Chi tiết Pickup Tọa độ</div>
                        <div style="font-size: 0.74rem; color: var(--text-muted); margin-top: 2px;">6 tệp gồm Date/Time, Latitude, Longitude và mã Base.</div>
                    </div>
                    <div class="bento-card">
                        <div class="stat-value" style="color: var(--uber-green);">01 – 02/2015</div>
                        <div class="stat-label">Dữ liệu Đội Xe FOIL</div>
                        <div style="font-size: 0.74rem; color: var(--text-muted); margin-top: 2px;">Số xe hoạt động (active_vehicles) và số chuyến (trips).</div>
                    </div>
                </div>

                <div class="bento-grid grid-cols-2">
                    <div class="bento-card">
                        <h4 style="font-weight: 700; color: var(--cyan); margin-bottom: 4px; font-size: 0.88rem;">🎯 Mục tiêu Thực nghiệm của Nhóm</h4>
                        <p class="card-desc">Sử dụng dữ liệu lịch sử để phân tích quy luật nhu cầu thời gian, gom cụm khu vực tập trung khách và đo lường hiệu suất mô hình AI so với phương pháp cổ điển.</p>
                    </div>

                    <div class="bento-card" style="border-left: 3px solid var(--amber);">
                        <h4 style="font-weight: 700; color: var(--amber); margin-bottom: 4px; font-size: 0.88rem;">⚠️ Giới hạn Dữ liệu Cần Minh bạch</h4>
                        <p class="card-desc">Bộ dữ liệu công khai <strong>không có doanh thu, giá cước, thời gian chờ hoặc điểm đánh giá</strong>. Vì vậy, nhóm tập trung kiểm chứng kỹ thuật thuật toán, không kết luận doanh thu.</p>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Chuẩn mực học thuật</strong>
                    Kết quả thực nghiệm trên Colab minh chứng rằng các kỹ thuật AI có thể xử lý hiệu quả dữ liệu quy mô lớn tương tự Uber, không thay thế cho số liệu tài chính nội bộ của Uber.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 10: THỰC NGHIỆM 1 - DỰ BÁO NHU CẦU & BIỂU ĐỒ SO SÁNH ================= -->
        <section class="slide" id="slide-9" data-part="PHẦN 3 • THỰC NGHIỆM COLAB">
            <div class="glass-panel">
                <div class="section-tag">Slide 10 • Thực nghiệm 1: Phân loại Nhu cầu</div>
                <h2 class="slide-title">Dự Báo Nhu Cầu: Random Forest vs Truyền Thống</h2>
                <p class="slide-subtitle">So sánh định lượng 4 chỉ số hiệu năng phân loại nhu cầu gọi xe.</p>

                <!-- BIỂU ĐỒ SO SÁNH 2: Multi-metric Grouped Bar Chart -->
                <div style="display: grid; grid-template-columns: 1.2fr 1fr; gap: 18px; align-items: center;">
                    <!-- Grouped Bar Chart Container -->
                    <div style="background: rgba(13, 20, 36, 0.85); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 14px; height: 250px; position: relative;">
                        <canvas id="chart-rf-accuracy"></canvas>
                    </div>

                    <!-- Metric Breakdown Cards -->
                    <div>
                        <div class="bento-card" style="background: rgba(0, 230, 118, 0.08); border-color: rgba(0, 230, 118, 0.3); margin-bottom: 10px;">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div style="font-size: 0.72rem; color: var(--uber-green); font-weight: 700;">CHÊNH LỆCH ĐỘ CHÍNH XÁC (ACCURACY)</div>
                                <span style="font-family: var(--font-mono); font-size: 1.4rem; font-weight: 800; color: #fff;">+15,38%</span>
                            </div>
                            <div style="font-size: 0.74rem; color: #cbd5e1; margin-top: 3px;">
                                AI đạt <strong>84,6%</strong> so với phương pháp ngưỡng truyền thống chỉ <strong>69,2%</strong>.
                            </div>
                        </div>

                        <div class="bento-card" style="padding: 10px 14px;">
                            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; text-align: center;">
                                <div>
                                    <div style="font-size: 0.68rem; color: var(--text-dim);">PRECISION</div>
                                    <div style="font-size: 1rem; font-weight: 700; color: var(--cyan); font-family: var(--font-mono);">0,860</div>
                                </div>
                                <div>
                                    <div style="font-size: 0.68rem; color: var(--text-dim);">RECALL</div>
                                    <div style="font-size: 1rem; font-weight: 700; color: var(--cyan); font-family: var(--font-mono);">0,846</div>
                                </div>
                                <div>
                                    <div style="font-size: 0.68rem; color: var(--text-dim);">F1-SCORE</div>
                                    <div style="font-size: 1rem; font-weight: 700; color: var(--uber-green); font-family: var(--font-mono);">0,849</div>
                                </div>
                            </div>
                            <div style="font-size: 0.72rem; color: var(--text-dim); margin-top: 6px; text-align: center;">
                                Model: 250 cây, min_samples_leaf=2. Features: lag1, lag7, vehicle_lag1, rolling7, weekday, month.
                            </div>
                        </div>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Nhận xét chuyên sâu</strong>
                    Random Forest vượt trội hoàn toàn phương pháp ngưỡng lag1 nhờ kết hợp đa đặc trưng chuỗi thời gian và tính mùa vụ. F1-Score 0,849 chứng minh mô hình cân bằng tối ưu giữa Precision và Recall trên cả 3 phân lớp.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 11: THỰC NGHIỆM 2 - GOM CỤM KHÔNG GIAN & BIỂU ĐỒ SO SÁNH ================= -->
        <section class="slide" id="slide-10" data-part="PHẦN 3 • THỰC NGHIỆM COLAB">
            <div class="glass-panel">
                <div class="section-tag">Slide 11 • Thực nghiệm 2: Phân tích Không gian</div>
                <h2 class="slide-title">Gom Cụm Khu Vực: K-Means (7 Cụm) vs 960 Ô Lưới</h2>
                <p class="slide-subtitle">So sánh mức độ tối ưu không gian ra quyết định điều phối.</p>

                <!-- BIỂU ĐỒ SO SÁNH 3: Horizontal Bar Chart + Doughnut Chart -->
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; align-items: center;">
                    <!-- Horizontal Bar: 960 Grid vs 7 Clusters -->
                    <div style="background: rgba(13, 20, 36, 0.85); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 14px; height: 235px; position: relative;">
                        <div style="font-size: 0.78rem; font-weight: 700; color: var(--cyan); margin-bottom: 4px;">📊 So sánh Số Đơn vị Không gian Điều phối</div>
                        <canvas id="chart-spatial-reduction"></canvas>
                        <div style="font-size: 0.7rem; color: var(--uber-green); text-align: center; margin-top: 2px;">
                            ⚡ Giảm 99,3% độ phức tạp tính toán điều phối!
                        </div>
                    </div>

                    <!-- Doughnut: Distribution of 50k points in 7 clusters -->
                    <div style="background: rgba(13, 20, 36, 0.85); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 14px; height: 235px; position: relative;">
                        <div style="font-size: 0.78rem; font-weight: 700; color: var(--cyan); margin-bottom: 4px;">📍 Phân bố 50.000 Pickups vào 7 Cụm</div>
                        <canvas id="chart-kmeans-clusters"></canvas>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Ý nghĩa kinh doanh & So sánh thực tế</strong>
                    Hai cụm lớn nhất (Cụm 0 & 6) chiếm tới 80,2% tổng nhu cầu. Trong thực tế vận hành, Uber sử dụng hệ thống hexagon H3 (độ phân giải hex-9) để chia nhỏ thành phố và dự báo thu nhập mỗi 10 phút.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 12: THỰC NGHIỆM 3 - BẤT THƯỜNG & BIỂU ĐỒ SO SÁNH ================= -->
        <section class="slide" id="slide-11" data-part="PHẦN 3 • THỰC NGHIỆM COLAB">
            <div class="glass-panel">
                <div class="section-tag">Slide 12 • Thực nghiệm 3: Apriori & Isolation Forest</div>
                <h2 class="slide-title">Khai Phá Luật Kết Hợp & Phát Hiện Bất Thường</h2>
                <p class="slide-subtitle">So sánh năng lực phát hiện bất thường: Robust Z-Score vs AI Isolation Forest.</p>

                <!-- BIỂU ĐỒ SO SÁNH 4: Anomaly Detection Performance Comparison -->
                <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 16px; align-items: center;">
                    <!-- Chart.js Bar Comparison -->
                    <div style="background: rgba(13, 20, 36, 0.85); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 14px; height: 235px; position: relative;">
                        <div style="font-size: 0.78rem; font-weight: 700; color: var(--surge-pink); margin-bottom: 4px;">📊 So sánh Năng lực Phát hiện Bất thường</div>
                        <canvas id="chart-anomaly-comparison"></canvas>
                    </div>

                    <!-- Apriori Basket Info -->
                    <div class="bento-card" style="border-top: 3px solid var(--purple); padding: 12px 14px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <h3 class="card-title" style="margin: 0; color: var(--purple); font-size: 0.9rem;">🛒 Luật Kết Hợp – Apriori</h3>
                            <span style="font-family: var(--font-mono); font-size: 0.68rem; color: var(--purple);">BASKET ANALYSIS</span>
                        </div>
                        <p class="card-desc" style="font-size: 0.76rem; line-height: 1.5;">
                            • <strong>Basket theo giờ:</strong> Khung thời gian (Đêm/Sáng/Trưa/Chiều/Tối) + Top 4 khu vực pickup.<br>
                            • <strong>Thông số:</strong> Min_support = 0,01, max_len = 3, Confidence ≥ 0,1.<br>
                            • <strong>Kết quả:</strong> Các luật có <strong>Lift > 1</strong> khẳng định tương quan chặt chẽ giữa khung giờ cao điểm tối và các khu vực trọng điểm Manhattan.
                        </p>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Lưu ý quan trọng khi trình bày</strong>
                    Số lượng bất thường phát hiện không đồng nghĩa với lỗi vận hành thực tế. Vì dữ liệu công khai không có nhãn ground-truth, mô hình dùng để nhận diện các thay đổi hình thái dữ liệu bất ngờ.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 13: SO SÁNH TỔNG THỂ BẰNG BIỂU ĐỒ RADAR ================= -->
        <section class="slide" id="slide-12" data-part="PHẦN 4 • ĐÁNH GIÁ HIỆU QUẢ">
            <div class="glass-panel">
                <div class="section-tag">Slide 13 • Đánh giá Toàn diện</div>
                <h2 class="slide-title">So Sánh Tổng Thể: Phương Pháp Truyền Thống vs AI</h2>
                <p class="slide-subtitle">Trực quan hóa sự vượt trội toàn diện của AI trên 4 bài toán kinh doanh cốt lõi.</p>

                <!-- BIỂU ĐỒ SO SÁNH 5: Comprehensive Radar Comparison Chart -->
                <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 18px; align-items: center;">
                    <!-- Radar Chart Container -->
                    <div style="background: rgba(13, 20, 36, 0.85); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 14px; height: 260px; position: relative;">
                        <canvas id="chart-overall-radar"></canvas>
                    </div>

                    <!-- 2-Sided Impact Cards -->
                    <div style="display: flex; flex-direction: column; gap: 10px;">
                        <div class="bento-card" style="padding: 10px 14px; border-left: 3px solid var(--uber-green);">
                            <h4 style="color: var(--uber-green); font-size: 0.85rem; margin-bottom: 2px;">🏢 Tác Động Cho Doanh Nghiệp</h4>
                            <div style="font-size: 0.74rem; color: #cbd5e1; line-height: 1.45;">
                                • Tối ưu điều phối đón đầu nhu cầu, giảm chi phí xe chạy rỗng.<br>
                                • Nâng cao hiệu suất khai thác đội xe nhờ cân bằng động bằng Surge Pricing.
                            </div>
                        </div>

                        <div class="bento-card" style="padding: 10px 14px; border-left: 3px solid var(--cyan);">
                            <h4 style="color: var(--cyan); font-size: 0.85rem; margin-bottom: 2px;">🙋 Tác Động Cho Khách Hàng</h4>
                            <div style="font-size: 0.74rem; color: #cbd5e1; line-height: 1.45;">
                                • Tăng xác suất tìm thấy tài xế trong giờ cao điểm lên gấp nhiều lần.<br>
                                • Giảm rõ rệt thời gian chờ và hiển thị ETA chính xác nhờ DeepETA.
                            </div>
                        </div>

                        <div style="background: rgba(255, 255, 255, 0.04); padding: 8px 12px; border-radius: 8px; font-size: 0.72rem; color: var(--text-dim);">
                            <strong>Phân tách 2 nguồn bằng chứng:</strong> Tài liệu chính thức Uber Engineering vs Thực nghiệm mô phỏng trên bộ dữ liệu NYC 9 triệu bản ghi.
                        </div>
                    </div>
                </div>

                <div class="speaker-highlight-box">
                    <strong>Phân tách 2 nguồn bằng chứng</strong>
                    1. <em>Uber chính thức:</em> DeepETA, Surge Pricing, Michelangelo (400+ use-cases, 15M dự đoán/s).<br>
                    2. <em>Colab thực nghiệm:</em> Đạt Accuracy 0,846, tối ưu 7 cụm không gian từ 9M bản ghi NYC.
                </div>
            </div>
        </section>

        <!-- ================= SLIDE 14: ÁP DỤNG TẠI VIỆT NAM & KẾT LUẬN ================= -->
        <section class="slide" id="slide-13" data-part="PHẦN 4 • TỔNG KẾT & VIỆT NAM">
            <div class="glass-panel">
                <div class="section-tag">Slide 14 • Triển vọng & Kết luận</div>
                <h2 class="slide-title">Khả Năng Áp Dụng Tại Việt Nam & Kết Luận</h2>
                <p class="slide-subtitle">Triển vọng cho Grab, Be, Xanh SM và các hãng taxi truyền thống trong kỷ nguyên kinh tế số.</p>

                <div class="bento-grid grid-cols-3" style="gap: 12px; margin-bottom: 12px;">
                    <div class="bento-card" style="border-top: 3px solid var(--uber-green);">
                        <h3 class="card-title" style="color: var(--uber-green); font-size: 0.9rem;">✅ Khả Năng Áp Dụng</h3>
                        <p class="card-desc">
                            Hoàn toàn khả thi cho các nền tảng tại Việt Nam:<br>
                            • <strong>Grab, Be, Xanh SM</strong><br>
                            • Taxi truyền thống (Mai Linh, Vinasun...) đang chuyển đổi số ứng dụng.
                        </p>
                    </div>

                    <div class="bento-card" style="border-top: 3px solid var(--cyan);">
                        <h3 class="card-title" style="color: var(--cyan); font-size: 0.9rem;">⚙️ Điều Kiện Tiên Quyết</h3>
                        <p class="card-desc">
                            • Dữ liệu GPS lớn (hàng triệu bản ghi).<br>
                            • Hạ tầng Streaming Pipeline xử lý thời gian thực.<br>
                            • Đội ngũ kỹ sư Data Science / MLOps.<br>
                            • Tuân thủ nghiêm ngặt <strong>Nghị định 13/2023/NĐ-CP</strong> bảo vệ dữ liệu cá nhân.
                        </p>
                    </div>

                    <div class="bento-card" style="border-top: 3px solid var(--surge-pink);">
                        <h3 class="card-title" style="color: var(--surge-pink); font-size: 0.9rem;">🚧 Thách Thức Bản Địa</h3>
                        <p class="card-desc">
                            • <strong>Giao thông xe máy:</strong> Mật độ xe máy cực cao, luồng di chuyển hỗn hợp và ngõ ngách sâu.<br>
                            • Chi phí hạ tầng cloud & GPU đắt đỏ.<br>
                            • Yêu cầu minh bạch thuật toán định giá để tránh phản ứng tiêu cực.
                        </p>
                    </div>
                </div>

                <!-- 3 Final Conclusions -->
                <div class="bento-card" style="background: rgba(0, 240, 255, 0.04); border-color: rgba(0, 240, 255, 0.2); padding: 12px 16px; margin-bottom: 10px;">
                    <div style="font-weight: 800; color: #fff; margin-bottom: 4px; font-size: 0.88rem;">🏆 3 KẾT LUẬN CHIẾN LƯỢC:</div>
                    <div style="font-size: 0.78rem; color: #cbd5e1; line-height: 1.5;">
                        <strong>1. AI là lõi vận hành sống còn:</strong> Michelangelo chứng minh AI không phải là thử nghiệm mà là xương sống quyết định hiệu quả kinh doanh của nền tảng.<br>
                        <strong>2. Năng lực vượt trội của kỹ thuật AI:</strong> Thực nghiệm chứng minh Random Forest tăng +15,38% Accuracy và K-Means tối ưu hóa gom cụm không gian vượt bậc so với phương pháp thủ công.<br>
                        <strong>3. Tiềm năng Việt Nam to lớn:</strong> Các doanh nghiệp Việt có đầy đủ cơ hội bứt phá nếu đầu tư bài bản vào hạ tầng dữ liệu và bản địa hóa thuật toán cho đặc thù giao thông Việt Nam.
                    </div>
                </div>

                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="font-size: 0.74rem; color: var(--text-dim); font-family: var(--font-mono);">
                        © 2026 KHOA HỌC DỮ LIỆU • NHÓM THỰC NGHIỆM UBER AI
                    </div>
                    <button class="hud-btn primary" id="btn-celebrate-end">
                        🎉 Chúc mừng & Thảo luận (Q&A)
                    </button>
                </div>
            </div>
        </section>

    </main>

    <!-- Bottom HUD Navigation Dock -->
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
    </footer>

    <!-- Right Side Dot Indicators -->
    <nav class="right-dots-nav" id="dots-container"></nav>

    <!-- Presenter Notes Modal Drawer -->
    <aside id="notes-drawer">
        <div class="notes-header">
            <div class="notes-title">Ghi Chú Người Thuyết Trình</div>
            <button id="btn-close-notes" style="background: none; border: none; color: #fff; cursor: pointer; font-size: 1.1rem;">✕</button>
        </div>
        <div class="notes-body" id="notes-content">
            <!-- Injected dynamically per slide -->
        </div>
    </aside>

    <!-- Table of Contents Drawer -->
    <aside id="toc-drawer">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 1px solid rgba(255,255,255,0.1);">
            <div style="font-family: var(--font-display); font-weight: 700; font-size: 1rem; color: #fff;">Mục Lục 14 Slide</div>
            <button id="btn-close-toc" style="background: none; border: none; color: #fff; cursor: pointer; font-size: 1.1rem;">✕</button>
        </div>
        <div id="toc-list"></div>
    </aside>

    <!-- ================= JAVASCRIPT LOGIC ================= -->
    <script>
        // --- 1. DATA DEFINITIONS FOR 14 SLIDES WITH PHONETIC VIETNAMESE SCRIPTS ---
        // Punctuation and phrasing designed for natural breathing pauses and pure Vietnamese intonation
        const SLIDES_DATA = [
            {
                title: "Trang bìa",
                part: "PHẦN 1 • GIỚI THIỆU BÀI TOÁN",
                cameraPos: { x: 0, y: 35, z: 70 },
                cameraLookAt: { x: 0, y: 5, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 0.2,
                speechSentences: [],
                notes: "Chào mừng quý thầy cô và các bạn. Hôm nay nhóm xin đại diện trình bày đề tài: 'Ứng dụng Trí tuệ Nhân tạo (AI) và Khai phá Dữ liệu trong Hoạt động Kinh doanh của Uber'. Giảng viên hướng dẫn: Giáo viên Nguyễn Ngọc Dung. Bài thuyết trình gồm 4 phần: Tổng quan doanh nghiệp, Dữ liệu & Kỹ thuật AI, Thực nghiệm đối chuẩn trên bộ dữ liệu 9 triệu bản ghi NYC, và Đánh giá tiềm năng áp dụng tại Việt Nam."
            },
            {
                title: "Tổng quan về Uber",
                part: "PHẦN 1 • TỔNG QUAN DOANH NGHIỆP",
                cameraPos: { x: -30, y: 18, z: 50 },
                cameraLookAt: { x: -5, y: 2, z: 0 },
                lightColor: 0x00e676,
                hexHeightMultiplier: 0.4,
                speechSentences: [
                    "Kính chào quý thầy cô và các bạn, Slide 2 giới thiệu tổng quan về nền tảng Uber.",
                    "Về bản chất, Uber không đơn thuần là ứng dụng gọi xe thông thường.",
                    "Đây là một siêu nền tảng vận hành tự động, dựa trên luồng dữ liệu thời gian thực liên tục.",
                    "Hệ thống phải xử lý dữ liệu vị trí vệ tinh, liên tục cân bằng cung cầu, và đưa ra hàng triệu quyết định tốc độ cao mỗi giây trên các dịch vụ gọi xe, giao đồ ăn Uber Eats, và vận chuyển logistics."
                ],
                notes: "Uber không chỉ là ứng dụng gọi xe thông thường. Về bản chất kỹ thuật, Uber là một siêu nền tảng vận hành tự động dựa trên luồng dữ liệu liên tục, cần đưa ra quyết định tốc độ cao tính bằng mili-giây về việc ghép tài xế, định giá và tối ưu hành trình."
            },
            {
                title: "Những bài toán kinh doanh",
                part: "PHẦN 1 • BÀI TOÁN KINH DOANH",
                cameraPos: { x: 30, y: 25, z: 45 },
                cameraLookAt: { x: 5, y: 5, z: 0 },
                lightColor: 0xa855f7,
                hexHeightMultiplier: 0.3,
                speechSentences: [
                    "Ở Slide 3, Uber phải giải quyết đồng thời bốn bài toán kinh doanh cốt lõi.",
                    "Thứ nhất là dự báo nhu cầu gọi xe, để chủ động điều phối tài xế đón đầu trước khi khách đặt.",
                    "Thứ hai là phân bổ nguồn cung xe hợp lý, xóa bỏ triệt để nghịch lý nơi thừa xe nơi thiếu xe.",
                    "Thứ ba là cơ chế định giá linh hoạt Sớt Pờ-rai-xinh, tự động tăng giá khi cầu vượt cung để kích thích tài xế trực tuyến.",
                    "Và thứ tư là dự đoán thời gian đón khách I-Ti-Ei với độ chính xác từng giây."
                ],
                notes: "4 bài toán sống còn: 1. Dự báo nhu cầu; 2. Phân bổ tài xế; 3. Định giá linh hoạt Surge Pricing; 4. Dự đoán ETA. Để giải quyết các bài toán trên, Uber khai thác toàn bộ dữ liệu từ hoạt động của nền tảng và sử dụng các mô hình dự báo, tối ưu hóa và học máy hiện đại."
            },
            {
                title: "Dữ liệu Uber thu thập",
                part: "PHẦN 2 • HỆ SINH THÁI DỮ LIỆU",
                cameraPos: { x: 0, y: 16, z: 40 },
                cameraLookAt: { x: 0, y: 0, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 0.6,
                speechSentences: [
                    "Slide 4 mô tả sáu luồng dữ liệu đa chiều được truyền liên tục về hệ thống Uber.",
                    "Bao gồm dữ liệu định vị Gi-Pi-Éch, dữ liệu thời gian chu kỳ và mùa vụ, thông tin chi tiết từng chuyến đi, trạng thái hoạt động của đội xe, dữ liệu tốc độ giao thông thời gian thực, và các tương tác mở ứng dụng của người dùng.",
                    "Toàn bộ nguồn dữ liệu khổng lồ này, được xử lý qua đường ống truyền phát tốc độ cao, để nuôi dưỡng các mô hình học máy."
                ],
                notes: "6 nhóm dữ liệu này (Vị trí, Thời gian, Chuyến đi, Tài xế, Giao thông, Ứng dụng) liên tục được làm giàu vào streaming pipeline để cung cấp tín hiệu cho toàn bộ hệ thống Machine Learning của Uber."
            },
            {
                title: "Quy trình AI & Michelangelo",
                part: "PHẦN 2 • MLOPS MICHELANGELO",
                cameraPos: { x: 0, y: 9, z: 26 },
                cameraLookAt: { x: 0, y: 5, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 1.2,
                speechSentences: [
                    "Tại Slide 5, chúng ta quan sát kiến trúc siêu nền tảng MLOps Michelangelo.",
                    "Đây là xương sống công nghệ được Uber Engineering chuẩn hóa toàn diện.",
                    "Michelangelo hiện vận hành hơn 400 trường hợp sử dụng học máy hoạt động đồng thời, thực thi hơn 20 nghìn công việc huấn luyện mỗi tháng, và phục vụ hơn 15 triệu dự đoán thời gian thực mỗi giây.",
                    "Hệ thống tích hợp giám sát trôi dạt dữ liệu, và tự động khôi phục an toàn khi phát hiện bất thường."
                ],
                notes: "Nguồn minh chứng chính thức từ Uber Engineering (2025): Nền tảng Michelangelo là xương sống MLOps, vận hành hơn 400 use-cases ML đang hoạt động, thực thi hơn 20.000 training jobs mỗi tháng và phục vụ hơn 15 triệu dự đoán thời gian thực mỗi giây với cơ chế tự động rollback khi drift dữ liệu."
            },
            {
                title: "Các kỹ thuật AI sử dụng",
                part: "PHẦN 2 • KỸ THUẬT AI",
                cameraPos: { x: -24, y: 20, z: 36 },
                cameraLookAt: { x: 0, y: 2, z: 0 },
                lightColor: 0xa855f7,
                hexHeightMultiplier: 0.8,
                speechSentences: [
                    "Slide 6 tóm tắt bốn kỹ thuật Trí tuệ Nhân tạo và khai phá dữ liệu được nhóm đề xuất thực nghiệm.",
                    "Mô hình Ran-đầm Pho-rét để phân loại nhu cầu ngày tiếp theo thành ba mức: thấp, trung bình, và cao.",
                    "Thuật toán Kây-Min gom cụm các tọa độ đón khách thành các trung tâm mật độ tự nhiên.",
                    "Thuật toán A-pri-o-ri tìm quy luật kết hợp giữa khung giờ cao điểm và khu vực trung tâm.",
                    "Cùng mô hình Ai-xô-lây-shơn Pho-rét để phát hiện các biến động dữ liệu bất thường."
                ],
                notes: "Lưu ý học thuật: Đây là 4 kỹ thuật đại diện được nhóm đề xuất thực nghiệm (Random Forest, K-Means, Apriori, Isolation Forest). Trong thực tế sản xuất, Uber ứng dụng các nguyên lý tương đương: Demand Forecasting, H3 hexagon spatial clustering và Anomaly Detection trong chống gian lận."
            },
            {
                title: "Ứng dụng AI thực tế tại Uber",
                part: "PHẦN 2 • ỨNG DỤNG THỰC TẾ",
                cameraPos: { x: 24, y: 14, z: 32 },
                cameraLookAt: { x: 0, y: 2, z: 0 },
                lightColor: 0xff0055,
                hexHeightMultiplier: 1.5,
                speechSentences: [
                    "Slide 7 trình bày các đột phá AI đang vận hành thực tế tại Uber.",
                    "Đặc biệt là hệ thống Đíp I-Ti-Ei, ứng dụng hàm mất mát bất đối xứng A-xi-mét-rích Hu-bơ Lót, được vẽ trên biểu đồ so sánh.",
                    "Mô hình phạt nặng gấp đôi khi ước tính tài xế đến muộn, nhằm giữ uy tín với khách hàng.",
                    "Bên cạnh đó là thuật toán ghép cặp tối ưu hai phía, và cơ chế định giá linh hoạt Sớt Pờ-rai-xinh, tự động cân bằng cung cầu trên từng ô lục giác."
                ],
                notes: "Điểm kỹ thuật đắt giá: DeepETA sử dụng geospatial embeddings với O(1) hash lookup và Asymmetric Huber Loss để không bị ước tính trễ. DeepETT dùng Graph-aware Transformer tăng 6% độ chính xác cho chuyến dài. Surge pricing tự động cân bằng cung cầu."
            },
            {
                title: "Lịch sử tiến hóa Machine Learning",
                part: "PHẦN 2 • TIẾN HÓA HẠ TẦNG",
                cameraPos: { x: 0, y: 28, z: 52 },
                cameraLookAt: { x: 0, y: 2, z: 0 },
                lightColor: 0x00e676,
                hexHeightMultiplier: 0.5,
                speechSentences: [
                    "Slide 8 tóm lược hành trình tiến hóa học máy của Uber từ năm 2016 đến nay.",
                    "Từ khi ra mắt Michelangelo 1.0, Uber đã không ngừng mở rộng năng lực huấn luyện phân tán với Hô-rô-vót, xây dựng kho đặc trưng Pa-lét, và nâng cấp lên Michelangelo 2.0 trên nền tảng Rây và Cu-bơ-nét-tít.",
                    "Hiện nay, tỷ lệ ứng dụng học sâu Đíp Lơ-ninh trong các dự án trọng điểm đã vượt trên 60 phần trăm."
                ],
                notes: "Hành trình 15 năm: Từ năm 2015 xây Michelangelo đến 2017 dùng LSTM (giảm 14.09% SMAPE) và hiện nay Michelangelo 2.0 đã chuyển dịch hơn 60% dự án tier-1 sang Deep Learning với Ray, PyTorch và Triton server."
            },
            {
                title: "Bộ dữ liệu thực nghiệm NYC",
                part: "PHẦN 3 • THỰC NGHIỆM COLAB",
                cameraPos: { x: -16, y: 38, z: 46 },
                cameraLookAt: { x: 0, y: 0, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 1.0,
                speechSentences: [
                    "Bước sang Phần 3, Slide 9 giới thiệu bộ dữ liệu thực nghiệm gồm hơn 9 triệu lượt đón khách tại thành phố Niu Oóc do cơ quan quản lý taxi công bố.",
                    "Nhóm sử dụng bộ dữ liệu này để kiểm chứng năng lực thuật toán trong việc phân tích quy luật thời gian và không gian.",
                    "Đồng thời công khai tính minh bạch rằng bộ dữ liệu không có giá cước hay doanh thu thực tế."
                ],
                notes: "Giới hạn dữ liệu cần công khai minh bạch: Bộ dữ liệu 9.050.298 bản ghi từ NYC TLC không có doanh thu, giá cước hay thời gian chờ thực tế. Vì vậy, nhóm không kết luận về tăng doanh thu thực tế mà tập trung kiểm chứng chất lượng thuật toán."
            },
            {
                title: "Thực nghiệm 1: Dự báo nhu cầu",
                part: "PHẦN 3 • THỰC NGHIỆM COLAB",
                cameraPos: { x: 16, y: 22, z: 38 },
                cameraLookAt: { x: 0, y: 3, z: 0 },
                lightColor: 0x00e676,
                hexHeightMultiplier: 0.9,
                speechSentences: [
                    "Trên Slide 10, biểu đồ so sánh định lượng cho thấy sự vượt trội rõ rệt của mô hình AI Ran-đầm Pho-rét.",
                    "Độ chính xác Ác-cu-ra-si của AI đạt 84 phẩy 6 phần trăm, cao hơn phương pháp ngưỡng truyền thống 15 phẩy 38 điểm phần trăm.",
                    "Các chỉ số Pờ-ri-xi-shơn 0 phẩy 860 và Ép-Một sờ-co 0 phẩy 849, chứng minh mô hình phân loại rất cân bằng trên cả ba lớp nhu cầu."
                ],
                notes: "Kết quả Colab cốt lõi: Random Forest đạt Accuracy 0,846 so với phương pháp ngưỡng truyền thống 0,692 (+15,38 điểm %). F1-Score 0,849 chứng minh mô hình phân loại rất cân bằng giữa các lớp nhu cầu thấp/trung bình/cao."
            },
            {
                title: "Thực nghiệm 2: Phân tích không gian",
                part: "PHẦN 3 • THỰC NGHIỆM COLAB",
                cameraPos: { x: -18, y: 28, z: 40 },
                cameraLookAt: { x: 0, y: 0, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 2.2,
                speechSentences: [
                    "Tại Slide 11, biểu đồ thanh ngang so sánh số lượng đơn vị không gian ra quyết định.",
                    "Thuật toán Kây-Min đã rút gọn 960 ô lưới cố định truyền thống xuống chỉ còn 7 cụm chiến lược, giảm tới 99 phẩy 3 phần trăm độ phân mảnh không gian.",
                    "Biểu đồ hình tròn cho thấy hai cụm lớn nhất tại Mạn-hát-tân và trung tâm thương mại, chiếm hơn 80 phần trăm tổng nhu cầu đón khách."
                ],
                notes: "Kết quả gom cụm: K-Means giảm từ 960 ô lưới cố định xuống chỉ còn 7 cụm chiến lược. 2 cụm lớn nhất (Cụm 0 & 6) chiếm hơn 80% lưu lượng, tập trung tại Manhattan và các đầu mối giao thông."
            },
            {
                title: "Thực nghiệm 3: Apriori & Bất thường",
                part: "PHẦN 3 • THỰC NGHIỆM COLAB",
                cameraPos: { x: 20, y: 22, z: 42 },
                cameraLookAt: { x: 0, y: 2, z: 0 },
                lightColor: 0xa855f7,
                hexHeightMultiplier: 1.1,
                speechSentences: [
                    "Slide 12 biểu diễn biểu đồ so sánh giữa phương pháp thống kê Z-Sờ-co truyền thống và mô hình học máy Ai-xô-lây-shơn Pho-rét.",
                    "Trong khi Z-Sờ-co chỉ phân tích được một chiều dữ liệu đơn lẻ, thì AI có khả năng xét đồng thời nhiều chiều không gian và thời gian, giúp tăng độ nhạy phát hiện các sự kiện cực đoan và lọc nhiễu hiệu quả hơn gấp đôi."
                ],
                notes: "Apriori tìm thấy các luật kết hợp giữa khung giờ Tối và khu vực trung tâm với Lift > 1. Isolation Forest phát hiện các điểm biến động bất thường mà các phương pháp 1 chiều như Robust Z-score bỏ sót."
            },
            {
                title: "So sánh tổng thể & Tác động",
                part: "PHẦN 4 • ĐÁNH GIÁ HIỆU QUẢ",
                cameraPos: { x: 0, y: 26, z: 48 },
                cameraLookAt: { x: 0, y: 2, z: 0 },
                lightColor: 0x00f0ff,
                hexHeightMultiplier: 0.7,
                speechSentences: [
                    "Tại Slide 13, biểu đồ mạng nhện Ra-đa trực quan hóa sự so sánh tổng thể giữa hai phương pháp trên cả bốn bài toán vận hành.",
                    "Vùng màu xanh phát sáng của AI vượt trội hoàn toàn so với vùng màu xám của phương pháp truyền thống.",
                    "Giải pháp mang lại giá trị thiết thực: giúp doanh nghiệp tối ưu điều phối giảm xe chạy rỗng, và giúp khách hàng đón xe nhanh chóng với thời gian chờ tối thiểu."
                ],
                notes: "Cần phân tách 2 loại bằng chứng rõ ràng khi báo cáo: 1. Bằng chứng thực tế chính thức từ Uber Engineering; 2. Bằng chứng kiểm chứng thực nghiệm kỹ thuật của nhóm trên Colab."
            },
            {
                title: "Việt Nam & Kết luận",
                part: "PHẦN 4 • TỔNG KẾT & VIỆT NAM",
                cameraPos: { x: 0, y: 44, z: 64 },
                cameraLookAt: { x: 0, y: 6, z: 0 },
                lightColor: 0x00e676,
                hexHeightMultiplier: 1.4,
                speechSentences: [
                    "Cuối cùng tại Slide 14, tiềm năng ứng dụng mô hình AI của Uber tại Việt Nam là hoàn toàn khả thi cho Gờ-ráp, Be, Xanh Ét-Em và taxi truyền thống.",
                    "Tuy nhiên, doanh nghiệp cần đầu tư hạ tầng dữ liệu luồng, bản địa hóa sâu sắc trước đặc thù giao thông xe máy đông đúc, và tuân thủ nghiêm ngặt Nghị định 13 về bảo vệ dữ liệu cá nhân.",
                    "Xin chân thành cảm ơn cô giáo và các bạn đã chú ý lắng nghe bài thuyết trình!"
                ],
                notes: "Áp dụng tại Việt Nam: Hoàn toàn khả thi cho Grab, Be, Xanh SM, nhưng cần lưu ý đặc thù mật độ xe máy rất cao và ngõ ngách nhỏ, đòi hỏi bản địa hóa sâu sắc và tuân thủ Nghị định 13/2023/NĐ-CP về an toàn dữ liệu cá nhân."
            }
        ];

        let currentSlideIndex = 0;
        let isTransitioning = false;
        let soundEnabled = true;

        // --- 2. NATURAL VIETNAMESE SPEECH SYNTHESIS ENGINE ---
        let voiceEnabled = true; // Voice ON by default
        let narratorSpeed = 1.0;
        let isSpeaking = false;
        let currentSentenceIdx = 0;
        let activeUtterance = null;
        let sentenceTimeout = null;

        const captionDisplay = document.getElementById('caption-display');
        const narratorDock = document.getElementById('narrator-dock');
        const narIcon = document.getElementById('nar-icon');
        const narStateLabel = document.getElementById('nar-state-label');
        const voiceSelectBox = document.getElementById('voice-model-select');
        const btnHeaderVoiceToggle = document.getElementById('btn-header-voice-toggle');
        const voiceMasterIcon = document.getElementById('voice-master-icon');
        const voiceMasterText = document.getElementById('voice-master-text');

        // Populate Vietnamese Voice Models
        let availableViVoices = [];
        function populateVoiceList() {
            if (!('speechSynthesis' in window)) return;
            const voices = window.speechSynthesis.getVoices();
            availableViVoices = voices.filter(v => 
                v.lang === 'vi-VN' || v.lang === 'vi_VN' || v.lang.startsWith('vi') ||
                v.name.toLowerCase().includes('vietnam') || v.name.toLowerCase().includes('vietnamese') ||
                v.name.toLowerCase().includes('hoaimy') || v.name.toLowerCase().includes('namminh')
            );

            voiceSelectBox.innerHTML = '';
            if (availableViVoices.length > 0) {
                availableViVoices.forEach((v, i) => {
                    const opt = document.createElement('option');
                    opt.value = v.name;
                    let label = v.name;
                    if (label.includes('HoaiMy')) label = '🎤 Hoài My (Microsoft Natural Nữ)';
                    else if (label.includes('NamMinh')) label = '🎤 Nam Minh (Microsoft Natural Nam)';
                    else if (label.includes('Google')) label = '🎤 Google Tiếng Việt';
                    else if (label.includes('An')) label = '🎤 An (Microsoft Tiếng Việt)';
                    opt.textContent = label;
                    voiceSelectBox.appendChild(opt);
                });
            } else {
                const opt = document.createElement('option');
                opt.value = 'default';
                opt.textContent = '🎤 Giọng Tiếng Việt Mặc Định';
                voiceSelectBox.appendChild(opt);
            }
        }

        if ('speechSynthesis' in window) {
            populateVoiceList();
            window.speechSynthesis.onvoiceschanged = populateVoiceList;
        }

        function getSelectedVoice() {
            if (!('speechSynthesis' in window) || availableViVoices.length === 0) return null;
            const chosenName = voiceSelectBox.value;
            return availableViVoices.find(v => v.name === chosenName) ||
                   availableViVoices.find(v => v.name.includes('HoaiMy')) ||
                   availableViVoices.find(v => v.name.includes('NamMinh')) ||
                   availableViVoices.find(v => v.name.includes('Google')) ||
                   availableViVoices[0];
        }

        // Sentence-by-sentence natural breathing narrator
        function stopSpeaking() {
            if (sentenceTimeout) clearTimeout(sentenceTimeout);
            if ('speechSynthesis' in window) {
                window.speechSynthesis.cancel();
            }
            isSpeaking = false;
            narratorDock.classList.add('paused');
            narIcon.textContent = "▶️";
            narStateLabel.textContent = "Phát";
        }

        function speakSentence(sentences, idx) {
            if (!voiceEnabled || idx >= sentences.length || currentSlideIndex === 0) {
                stopSpeaking();
                if (currentSlideIndex === 0) {
                    captionDisplay.textContent = "Slide 1: Trang bìa (Cuộn chuột sang Slide 2 để nghe thuyết minh tiếng Việt...)";
                }
                return;
            }

            const sentence = sentences[idx].trim();
            if (!sentence) {
                speakSentence(sentences, idx + 1);
                return;
            }

            currentSentenceIdx = idx;
            captionDisplay.textContent = `[${idx + 1}/${sentences.length}] ${sentence}`;
            narIcon.textContent = "⏸️";
            narStateLabel.textContent = "Tạm dừng";
            narratorDock.classList.remove('paused', 'muted');

            const utterance = new SpeechSynthesisUtterance(sentence);
            utterance.lang = 'vi-VN';
            utterance.rate = narratorSpeed;
            utterance.pitch = 1.0;

            const chosenVoice = getSelectedVoice();
            if (chosenVoice) utterance.voice = chosenVoice;

            utterance.onstart = () => {
                isSpeaking = true;
                narratorDock.classList.remove('paused');
            };

            utterance.onend = () => {
                // Natural breathing pause between sentences: 180ms
                sentenceTimeout = setTimeout(() => {
                    speakSentence(sentences, idx + 1);
                }, 180);
            };

            utterance.onerror = () => {
                sentenceTimeout = setTimeout(() => {
                    speakSentence(sentences, idx + 1);
                }, 180);
            };

            activeUtterance = utterance;
            window.speechSynthesis.speak(utterance);
        }

        function startSlideNarration(slideIdx) {
            stopSpeaking();
            if (!voiceEnabled || slideIdx === 0) {
                narratorDock.classList.add('paused');
                if (slideIdx === 0) {
                    captionDisplay.textContent = "Slide 1: Trang bìa (Cuộn chuột sang Slide 2 để nghe thuyết minh tiếng Việt...)";
                } else {
                    captionDisplay.textContent = "🔇 Voice đang TẮT. Bấm 'Voice: BẬT' ở thanh trên hoặc nhấn phím V để nghe đọc.";
                }
                return;
            }

            const sentences = SLIDES_DATA[slideIdx].speechSentences || [];
            if (sentences.length > 0) {
                speakSentence(sentences, 0);
            }
        }

        // Toggle Voice Master
        function toggleVoiceMaster() {
            voiceEnabled = !voiceEnabled;
            if (voiceEnabled) {
                btnHeaderVoiceToggle.classList.remove('muted');
                voiceMasterIcon.textContent = "🔊";
                voiceMasterText.textContent = "Voice: BẬT (Phím V)";
                narratorDock.classList.remove('muted');
                playSound('click');
                startSlideNarration(currentSlideIndex);
            } else {
                btnHeaderVoiceToggle.classList.add('muted');
                voiceMasterIcon.textContent = "🔇";
                voiceMasterText.textContent = "Voice: TẮT (Phím V)";
                narratorDock.classList.add('muted');
                stopSpeaking();
                captionDisplay.textContent = "🔇 Voice đã tắt. Nhấn V hoặc bấm nút trên để bật lại.";
                playSound('click');
            }
        }

        btnHeaderVoiceToggle.addEventListener('click', toggleVoiceMaster);

        // Narrator Dock Controls
        document.getElementById('btn-nar-toggle').addEventListener('click', () => {
            if (!('speechSynthesis' in window)) return;
            if (isSpeaking && !window.speechSynthesis.paused) {
                window.speechSynthesis.pause();
                narratorDock.classList.add('paused');
                narIcon.textContent = "▶️";
                narStateLabel.textContent = "Tiếp tục";
            } else if (window.speechSynthesis.paused) {
                window.speechSynthesis.resume();
                narratorDock.classList.remove('paused');
                narIcon.textContent = "⏸️";
                narStateLabel.textContent = "Tạm dừng";
            } else {
                startSlideNarration(currentSlideIndex);
            }
        });

        document.getElementById('btn-nar-replay').addEventListener('click', () => {
            startSlideNarration(currentSlideIndex);
        });

        voiceSelectBox.addEventListener('change', () => {
            if (isSpeaking) startSlideNarration(currentSlideIndex);
        });

        const speedBtn = document.getElementById('btn-nar-speed');
        const speeds = [1.0, 1.15, 1.25];
        let speedIdx = 0;
        speedBtn.addEventListener('click', () => {
            speedIdx = (speedIdx + 1) % speeds.length;
            narratorSpeed = speeds[speedIdx];
            speedBtn.textContent = narratorSpeed.toFixed(2) + 'x';
            if (isSpeaking) startSlideNarration(currentSlideIndex);
        });

        // --- 3. SYNTHESIZED WEB AUDIO SFX ---
        let audioCtx = null;
        function initAudio() {
            if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        }

        function playSound(type) {
            if (!soundEnabled) return;
            try {
                initAudio();
                if (audioCtx.state === 'suspended') audioCtx.resume();
                const now = audioCtx.currentTime;
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.connect(gain);
                gain.connect(audioCtx.destination);

                if (type === 'transition') {
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(280, now);
                    osc.frequency.exponentialRampToValueAtTime(560, now + 0.15);
                    gain.gain.setValueAtTime(0.08, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
                    osc.start(now);
                    osc.stop(now + 0.25);
                } else if (type === 'click') {
                    osc.type = 'triangle';
                    osc.frequency.setValueAtTime(800, now);
                    gain.gain.setValueAtTime(0.04, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.06);
                    osc.start(now);
                    osc.stop(now + 0.06);
                } else if (type === 'celebrate') {
                    [440, 554, 659, 880].forEach((freq, idx) => {
                        const o = audioCtx.createOscillator();
                        const g = audioCtx.createGain();
                        o.connect(g);
                        g.connect(audioCtx.destination);
                        o.frequency.setValueAtTime(freq, now + idx * 0.08);
                        g.gain.setValueAtTime(0.06, now + idx * 0.08);
                        g.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.08 + 0.4);
                        o.start(now + idx * 0.08);
                        o.stop(now + idx * 0.08 + 0.4);
                    });
                }
            } catch(e) {}
        }

        // --- 4. THREE.JS 3D SCENE SETUP ---
        const canvas = document.getElementById('webgl-canvas');
        const scene = new THREE.Scene();
        scene.fog = new THREE.FogExp2(0x06080e, 0.015);

        const camera = new THREE.PerspectiveCamera(50, window.innerWidth / window.innerHeight, 0.1, 1000);
        camera.position.set(SLIDES_DATA[0].cameraPos.x, SLIDES_DATA[0].cameraPos.y, SLIDES_DATA[0].cameraPos.z);
        camera.lookAt(SLIDES_DATA[0].cameraLookAt.x, SLIDES_DATA[0].cameraLookAt.y, SLIDES_DATA[0].cameraLookAt.z);

        const renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true });
        renderer.setSize(window.innerWidth, window.innerHeight);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        scene.add(ambientLight);

        const dynamicPointLight = new THREE.PointLight(0x00f0ff, 2.5, 120);
        dynamicPointLight.position.set(0, 15, 10);
        scene.add(dynamicPointLight);

        const cityLight1 = new THREE.PointLight(0xa855f7, 2, 80);
        cityLight1.position.set(-25, 10, -10);
        scene.add(cityLight1);

        const cityLight2 = new THREE.PointLight(0x00e676, 1.8, 80);
        cityLight2.position.set(25, 10, -10);
        scene.add(cityLight2);

        // Skyscraper City
        const cityGroup = new THREE.Group();
        const buildingBoxGeo = new THREE.BoxGeometry(1, 1, 1);
        const buildingMat = new THREE.MeshStandardMaterial({ color: 0x0c1324, roughness: 0.2, metalness: 0.8 });
        const edgeMat = new THREE.LineBasicMaterial({ color: 0x1e3a5f, transparent: true, opacity: 0.6 });

        const gridSize = 14;
        const spacing = 4.2;
        for (let i = -gridSize; i <= gridSize; i++) {
            for (let j = -gridSize; j <= gridSize; j++) {
                if (Math.abs(i) <= 1 && Math.abs(j) <= 6) continue;
                if (Math.random() > 0.45) continue;
                const height = Math.pow(Math.random(), 2.2) * 28 + 2;
                const bMesh = new THREE.Mesh(buildingBoxGeo, buildingMat);
                bMesh.scale.set(spacing * 0.72, height, spacing * 0.72);
                bMesh.position.set(i * spacing, height / 2, j * spacing);
                cityGroup.add(bMesh);

                const edges = new THREE.EdgesGeometry(buildingBoxGeo);
                const line = new THREE.LineSegments(edges, edgeMat);
                line.scale.copy(bMesh.scale);
                line.position.copy(bMesh.position);
                cityGroup.add(line);
            }
        }
        scene.add(cityGroup);

        const gridHelper = new THREE.GridHelper(160, 40, 0x00f0ff, 0x15233e);
        gridHelper.position.y = 0;
        scene.add(gridHelper);

        // H3 Hex Columns
        const hexGroup = new THREE.Group();
        const hexCylGeo = new THREE.CylinderGeometry(1.6, 1.6, 1, 6);
        const hexMat = new THREE.MeshStandardMaterial({
            color: 0x00f0ff,
            emissive: 0x002244,
            roughness: 0.3,
            metalness: 0.7,
            transparent: true,
            opacity: 0.75
        });
        const hexColumns = [];
        for (let hx = -4; hx <= 4; hx++) {
            for (let hz = -4; hz <= 4; hz++) {
                if (Math.hypot(hx, hz) > 4) continue;
                const hMesh = new THREE.Mesh(hexCylGeo, hexMat.clone());
                const xPos = hx * 3.2 + (hz % 2) * 1.6;
                const zPos = hz * 2.8;
                hMesh.position.set(xPos, 0.5, zPos);
                hMesh.scale.set(1, 0.5, 1);
                hexGroup.add(hMesh);
                hexColumns.push({
                    mesh: hMesh,
                    baseHeight: Math.random() * 3 + 1,
                    speed: Math.random() * 1.5 + 0.8
                });
            }
        }
        scene.add(hexGroup);

        // 7 K-Means Centroids
        const clusterCentroidsGroup = new THREE.Group();
        const clusterColors = [0x00e676, 0x64748b, 0x3b82f6, 0xf59e0b, 0xa855f7, 0xec4899, 0x00f0ff];
        const clusterCoords = [
            { x: -3, z: 2, size: 2.2 },
            { x: 12, z: -14, size: 0.8 },
            { x: 6, z: -6, size: 1.2 },
            { x: -7, z: -8, size: 1.1 },
            { x: 4, z: 8, size: 1.6 },
            { x: -10, z: 12, size: 0.9 },
            { x: 0, z: -1, size: 2.6 }
        ];

        clusterCoords.forEach((c, idx) => {
            const sphereGeo = new THREE.SphereGeometry(c.size * 0.8, 24, 24);
            const sphereMat = new THREE.MeshStandardMaterial({
                color: clusterColors[idx],
                emissive: clusterColors[idx],
                emissiveIntensity: 0.6,
                roughness: 0.2
            });
            const sMesh = new THREE.Mesh(sphereGeo, sphereMat);
            sMesh.position.set(c.x, 3.5, c.z);
            clusterCentroidsGroup.add(sMesh);

            const haloGeo = new THREE.RingGeometry(c.size * 1.1, c.size * 1.3, 32);
            const haloMat = new THREE.MeshBasicMaterial({ color: clusterColors[idx], side: THREE.DoubleSide, transparent: true, opacity: 0.6 });
            const haloMesh = new THREE.Mesh(haloGeo, haloMat);
            haloMesh.rotation.x = Math.PI / 2;
            haloMesh.position.set(c.x, 0.4, c.z);
            clusterCentroidsGroup.add(haloMesh);
        });
        clusterCentroidsGroup.visible = false;
        scene.add(clusterCentroidsGroup);

        // Michelangelo Core
        const coreGroup = new THREE.Group();
        coreGroup.position.set(0, 8, 0);
        const icoGeo = new THREE.IcosahedronGeometry(2.4, 2);
        const icoMat = new THREE.MeshStandardMaterial({ color: 0x00f0ff, emissive: 0x003366, wireframe: true, roughness: 0.3 });
        const coreMesh = new THREE.Mesh(icoGeo, icoMat);
        coreGroup.add(coreMesh);

        const ringGeo1 = new THREE.TorusGeometry(4.2, 0.04, 16, 64);
        const ringMat1 = new THREE.MeshBasicMaterial({ color: 0x00f0ff, transparent: true, opacity: 0.7 });
        const ring1 = new THREE.Mesh(ringGeo1, ringMat1);
        ring1.rotation.x = Math.PI / 2.5;
        coreGroup.add(ring1);

        const ringGeo2 = new THREE.TorusGeometry(5.4, 0.03, 16, 64);
        const ringMat2 = new THREE.MeshBasicMaterial({ color: 0xa855f7, transparent: true, opacity: 0.5 });
        const ring2 = new THREE.Mesh(ringGeo2, ringMat2);
        ring2.rotation.y = Math.PI / 3;
        coreGroup.add(ring2);
        scene.add(coreGroup);

        // Traffic Particles
        const particleCount = 650;
        const particleGeo = new THREE.BufferGeometry();
        const particlePositions = new Float32Array(particleCount * 3);
        const particleSpeeds = new Float32Array(particleCount);
        const particleColors = new Float32Array(particleCount * 3);

        for (let i = 0; i < particleCount; i++) {
            const isAvenue = Math.random() > 0.5;
            if (isAvenue) {
                particlePositions[i * 3] = (Math.random() - 0.5) * 4;
                particlePositions[i * 3 + 1] = 0.25;
                particlePositions[i * 3 + 2] = (Math.random() - 0.5) * 120;
            } else {
                particlePositions[i * 3] = (Math.random() - 0.5) * 120;
                particlePositions[i * 3 + 1] = 0.25;
                particlePositions[i * 3 + 2] = (Math.random() - 0.5) * 4;
            }
            particleSpeeds[i] = (Math.random() * 0.4 + 0.15);

            const cType = Math.random();
            if (cType > 0.6) {
                particleColors[i * 3] = 0.0; particleColors[i * 3 + 1] = 0.94; particleColors[i * 3 + 2] = 1.0;
            } else if (cType > 0.3) {
                particleColors[i * 3] = 0.0; particleColors[i * 3 + 1] = 0.9; particleColors[i * 3 + 2] = 0.46;
            } else {
                particleColors[i * 3] = 1.0; particleColors[i * 3 + 1] = 0.72; particleColors[i * 3 + 2] = 0.0;
            }
        }

        particleGeo.setAttribute('position', new THREE.BufferAttribute(particlePositions, 3));
        particleGeo.setAttribute('color', new THREE.BufferAttribute(particleColors, 3));
        const particleMat = new THREE.PointsMaterial({ size: 0.65, vertexColors: true, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending });
        const trafficPoints = new THREE.Points(particleGeo, particleMat);
        scene.add(trafficPoints);

        // Mouse Parallax
        let mouseX = 0, mouseY = 0;
        let targetLookAt = { ...SLIDES_DATA[0].cameraLookAt };
        window.addEventListener('mousemove', (e) => {
            mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
            mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
        });

        // Render Loop
        const clock = new THREE.Clock();
        function animate() {
            requestAnimationFrame(animate);
            const delta = clock.getDelta();
            const time = clock.getElapsedTime();

            coreMesh.rotation.y += 0.015;
            coreMesh.rotation.x += 0.008;
            ring1.rotation.z += 0.012;
            ring2.rotation.x -= 0.009;

            const currentMult = SLIDES_DATA[currentSlideIndex].hexHeightMultiplier || 0.5;
            hexColumns.forEach((hc, i) => {
                const wave = Math.sin(time * hc.speed + i) * 0.5 + 0.5;
                const targetH = Math.max(0.2, hc.baseHeight * currentMult * (wave * 0.6 + 0.4));
                hc.mesh.scale.y = THREE.MathUtils.lerp(hc.mesh.scale.y, targetH, 0.08);
                hc.mesh.position.y = hc.mesh.scale.y / 2;
            });

            const positions = particleGeo.attributes.position.array;
            for (let i = 0; i < particleCount; i++) {
                positions[i * 3 + 2] += particleSpeeds[i];
                if (positions[i * 3 + 2] > 60) positions[i * 3 + 2] = -60;
            }
            particleGeo.attributes.position.needsUpdate = true;

            const smoothLookX = targetLookAt.x + mouseX * 2.2;
            const smoothLookY = targetLookAt.y - mouseY * 1.4;
            camera.lookAt(smoothLookX, smoothLookY, targetLookAt.z);

            renderer.render(scene, camera);
        }
        animate();

        window.addEventListener('resize', () => {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        });

        // --- 5. SLIDE NAVIGATION & CAMERA CHOREOGRAPHY ---
        const slides = document.querySelectorAll('.slide');
        const progressBar = document.getElementById('progress-bar');
        const currentSlideNum = document.getElementById('current-slide-num');
        const bottomSlideTitle = document.getElementById('bottom-slide-title');
        const headerBreadcrumb = document.getElementById('header-breadcrumb');
        const notesContent = document.getElementById('notes-content');
        const dotsContainer = document.getElementById('dots-container');
        const tocList = document.getElementById('toc-list');

        SLIDES_DATA.forEach((s, idx) => {
            const dot = document.createElement('div');
            dot.className = `dot-nav-item ${idx === 0 ? 'active' : ''}`;
            dot.innerHTML = `<div class="dot-tooltip">${idx + 1}. ${s.title}</div>`;
            dot.addEventListener('click', () => goToSlide(idx));
            dotsContainer.appendChild(dot);

            const toc = document.createElement('div');
            toc.className = `toc-item ${idx === 0 ? 'active' : ''}`;
            toc.innerHTML = `
                <div>
                    <span class="part-tag">${s.part}</span>
                    <div style="font-weight: 600; margin-top: 2px;">${idx + 1}. ${s.title}</div>
                </div>
                <div style="font-family: var(--font-mono); font-size: 0.72rem; opacity: 0.5;">#${idx + 1}</div>
            `;
            toc.addEventListener('click', () => {
                goToSlide(idx);
                document.getElementById('toc-drawer').classList.remove('open');
            });
            tocList.appendChild(toc);
        });

        function updateSlideUI(index) {
            slides.forEach((sl, idx) => {
                if (idx === index) sl.classList.add('active');
                else sl.classList.remove('active');
            });

            const percent = ((index + 1) / SLIDES_DATA.length) * 100;
            progressBar.style.width = percent + '%';

            currentSlideNum.textContent = String(index + 1).padStart(2, '0');
            bottomSlideTitle.textContent = SLIDES_DATA[index].title;
            headerBreadcrumb.textContent = SLIDES_DATA[index].part;
            notesContent.innerHTML = SLIDES_DATA[index].notes;

            document.querySelectorAll('.dot-nav-item').forEach((d, i) => {
                if (i === index) d.classList.add('active');
                else d.classList.remove('active');
            });

            document.querySelectorAll('.toc-item').forEach((t, i) => {
                if (i === index) t.classList.add('active');
                else t.classList.remove('active');
            });

            clusterCentroidsGroup.visible = (index === 8 || index === 9 || index === 10);

            // Render Chart.js comparison charts when navigating to corresponding slides
            if (index === 6) renderLossComparisonChart(); // Slide 7
            if (index === 9) renderRFChart();             // Slide 10
            if (index === 10) { renderSpatialReductionChart(); renderKMeansChart(); } // Slide 11
            if (index === 11) renderAnomalyComparisonChart(); // Slide 12
            if (index === 12) renderOverallRadarChart();   // Slide 13

            // Start Natural Voice Narration for current slide
            startSlideNarration(index);
        }

        function goToSlide(newIndex) {
            if (newIndex < 0 || newIndex >= SLIDES_DATA.length || isTransitioning) return;
            isTransitioning = true;
            currentSlideIndex = newIndex;

            playSound('transition');
            updateSlideUI(currentSlideIndex);

            const target = SLIDES_DATA[currentSlideIndex];

            gsap.to(camera.position, {
                x: target.cameraPos.x,
                y: target.cameraPos.y,
                z: target.cameraPos.z,
                duration: 1.15,
                ease: "power2.inOut",
                onComplete: () => { isTransitioning = false; }
            });

            gsap.to(dynamicPointLight.color, {
                r: ((target.lightColor >> 16) & 255) / 255,
                g: ((target.lightColor >> 8) & 255) / 255,
                b: (target.lightColor & 255) / 255,
                duration: 0.9
            });

            gsap.to(targetLookAt, {
                x: target.cameraLookAt.x,
                y: target.cameraLookAt.y,
                z: target.cameraLookAt.z,
                duration: 1.15,
                ease: "power2.inOut"
            });
        }

        function nextSlide() {
            if (currentSlideIndex < SLIDES_DATA.length - 1) goToSlide(currentSlideIndex + 1);
        }

        function prevSlide() {
            if (currentSlideIndex > 0) goToSlide(currentSlideIndex - 1);
        }

        // --- 6. WHEEL & TOUCH SCROLL ENGINE ---
        let lastWheelTime = 0;
        window.addEventListener('wheel', (e) => {
            const now = Date.now();
            if (now - lastWheelTime < 650) return;
            if (e.deltaY > 20) {
                lastWheelTime = now;
                nextSlide();
            } else if (e.deltaY < -20) {
                lastWheelTime = now;
                prevSlide();
            }
        }, { passive: true });

        let touchStartY = 0;
        window.addEventListener('touchstart', (e) => { touchStartY = e.touches[0].clientY; }, { passive: true });
        window.addEventListener('touchend', (e) => {
            const touchEndY = e.changedTouches[0].clientY;
            const diff = touchStartY - touchEndY;
            if (Math.abs(diff) > 40) {
                if (diff > 0) nextSlide();
                else prevSlide();
            }
        }, { passive: true });

        // Keyboard navigation + Shortcut V to toggle Voice
        window.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
                e.preventDefault();
                nextSlide();
            } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft' || e.key === 'PageUp') {
                e.preventDefault();
                prevSlide();
            } else if (e.key === 'v' || e.key === 'V') {
                toggleVoiceMaster();
            } else if (e.key === 'f' || e.key === 'F') {
                toggleFullscreen();
            } else if (e.key === 'n' || e.key === 'N') {
                toggleNotes();
            } else if (e.key === 'm' || e.key === 'M') {
                toggleTOC();
            }
        });

        // Button Handlers
        document.getElementById('btn-next-slide').addEventListener('click', () => { playSound('click'); nextSlide(); });
        document.getElementById('btn-prev-slide').addEventListener('click', () => { playSound('click'); prevSlide(); });

        const notesDrawer = document.getElementById('notes-drawer');
        function toggleNotes() {
            playSound('click');
            notesDrawer.classList.toggle('open');
        }
        document.getElementById('btn-toggle-notes').addEventListener('click', toggleNotes);
        document.getElementById('btn-close-notes').addEventListener('click', () => notesDrawer.classList.remove('open'));

        const tocDrawer = document.getElementById('toc-drawer');
        function toggleTOC() {
            playSound('click');
            tocDrawer.classList.toggle('open');
        }
        document.getElementById('btn-toggle-toc').addEventListener('click', toggleTOC);
        document.getElementById('btn-close-toc').addEventListener('click', () => tocDrawer.classList.remove('open'));

        function toggleFullscreen() {
            playSound('click');
            if (!document.fullscreenElement) {
                document.documentElement.requestFullscreen().catch(() => {});
            } else {
                if (document.exitFullscreen) document.exitFullscreen();
            }
        }
        document.getElementById('btn-toggle-fullscreen').addEventListener('click', toggleFullscreen);

        document.getElementById('btn-toggle-sound').addEventListener('click', () => {
            soundEnabled = !soundEnabled;
            document.getElementById('sound-icon').textContent = soundEnabled ? '🔊' : '🔇';
            if (soundEnabled) playSound('click');
        });

        document.getElementById('btn-celebrate-end').addEventListener('click', () => {
            playSound('celebrate');
            if (typeof confetti === 'function') {
                confetti({ particleCount: 150, spread: 90, origin: { y: 0.65 } });
            }
        });

        // Surge Slider
        const surgeSlider = document.getElementById('surge-slider');
        const surgeValDisplay = document.getElementById('surge-val-display');
        const surgeImpactText = document.getElementById('surge-impact-text');

        surgeSlider.addEventListener('input', (e) => {
            const val = parseFloat(e.target.value);
            surgeValDisplay.textContent = val.toFixed(1) + 'x';
            const driverInc = Math.round((val - 1.0) * 35);
            const demandDec = Math.round((val - 1.0) * 22);
            surgeImpactText.innerHTML = `Tài xế online: <strong style="color: var(--uber-green);">+${driverInc}%</strong> | Nhu cầu: <strong style="color: var(--surge-pink); font-weight:700;">-${demandDec}%</strong>`;
            dynamicPointLight.intensity = 1.5 + (val - 1.0) * 1.5;
            if (val > 2.0) dynamicPointLight.color.setHex(0xff0055);
            else dynamicPointLight.color.setHex(0x00f0ff);
        });

        // ================= 7. CHART.JS COMPARISON CHARTS (5 BỘ BIỂU ĐỒ SO SÁNH) =================

        // BIỂU ĐỒ 1 (Slide 7): So sánh Hàm mất mát DeepETA (Symmetric MAE vs Asymmetric Huber Loss)
        let lossChartInstance = null;
        function renderLossComparisonChart() {
            if (lossChartInstance) return;
            const ctx = document.getElementById('chart-loss-comparison').getContext('2d');
            const labels = ['-4p (Đến rất sớm)', '-2p', '0 (Chuẩn)', '+2p', '+4p (Đến muộn)'];
            lossChartInstance = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [
                        {
                            label: 'Truyền thống (Symmetric MAE)',
                            data: [4, 2, 0, 2, 4],
                            borderColor: '#94a3b8',
                            backgroundColor: 'rgba(148, 163, 184, 0.1)',
                            borderDash: [5, 5],
                            tension: 0.1,
                            pointRadius: 4
                        },
                        {
                            label: 'DeepETA (Asymmetric Huber Loss)',
                            data: [1.8, 0.8, 0, 3.2, 7.5],
                            borderColor: '#00f0ff',
                            backgroundColor: 'rgba(0, 240, 255, 0.15)',
                            tension: 0.3,
                            fill: true,
                            pointRadius: 5,
                            pointBackgroundColor: '#00f0ff'
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { labels: { color: '#cbd5e1', font: { size: 10, family: 'Be Vietnam Pro' } } }
                    },
                    scales: {
                        y: {
                            grid: { color: 'rgba(255, 255, 255, 0.08)' },
                            ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 9 } }
                        },
                        x: {
                            grid: { color: 'rgba(255, 255, 255, 0.04)' },
                            ticks: { color: '#cbd5e1', font: { family: 'Be Vietnam Pro', size: 9 } }
                        }
                    }
                }
            });
        }

        // BIỂU ĐỒ 2 (Slide 10): So sánh 4 chỉ số hiệu năng (Accuracy, Precision, Recall, F1)
        let rfChartInstance = null;
        function renderRFChart() {
            if (rfChartInstance) return;
            const ctx = document.getElementById('chart-rf-accuracy').getContext('2d');
            rfChartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: ['Độ chính xác (Accuracy)', 'Độ chính xác lớp (Precision)', 'Độ phủ (Recall)', 'Điểm F1-Score'],
                    datasets: [
                        {
                            label: 'Truyền thống (Ngưỡng Lag1)',
                            data: [0.692, 0.680, 0.690, 0.685],
                            backgroundColor: 'rgba(148, 163, 184, 0.45)',
                            borderColor: '#94a3b8',
                            borderWidth: 1.5,
                            borderRadius: 6
                        },
                        {
                            label: 'AI (Random Forest 250 cây)',
                            data: [0.846, 0.860, 0.846, 0.849],
                            backgroundColor: 'rgba(0, 230, 118, 0.85)',
                            borderColor: '#00e676',
                            borderWidth: 1.5,
                            borderRadius: 6
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { labels: { color: '#cbd5e1', font: { size: 10, family: 'Be Vietnam Pro' } } },
                        tooltip: {
                            callbacks: {
                                label: (ctx) => `${ctx.dataset.label}: ${(ctx.raw * 100).toFixed(1)}%`
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            max: 1.0,
                            grid: { color: 'rgba(255, 255, 255, 0.08)' },
                            ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 9 } }
                        },
                        x: {
                            grid: { display: false },
                            ticks: { color: '#cbd5e1', font: { family: 'Be Vietnam Pro', size: 9, weight: 'bold' } }
                        }
                    }
                }
            });
        }

        // BIỂU ĐỒ 3A (Slide 11): So sánh Số lượng Đơn vị Không gian Điều phối (960 Ô vs 7 Cụm)
        let spatialChartInstance = null;
        function renderSpatialReductionChart() {
            if (spatialChartInstance) return;
            const ctx = document.getElementById('chart-spatial-reduction').getContext('2d');
            spatialChartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: ['Lưới cố định (Truyền thống)', 'K-Means AI (Gom cụm)'],
                    datasets: [{
                        label: 'Số đơn vị không gian ra quyết định',
                        data: [960, 7],
                        backgroundColor: [
                            'rgba(148, 163, 184, 0.5)',
                            'rgba(0, 240, 255, 0.85)'
                        ],
                        borderColor: ['#94a3b8', '#00f0ff'],
                        borderWidth: 1.5,
                        borderRadius: 6
                    }]
                },
                options: {
                    indexAxis: 'y',
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            callbacks: {
                                label: (ctx) => `${ctx.raw} đơn vị không gian`
                            }
                        }
                    },
                    scales: {
                        x: {
                            grid: { color: 'rgba(255, 255, 255, 0.08)' },
                            ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 9 } }
                        },
                        y: {
                            grid: { display: false },
                            ticks: { color: '#cbd5e1', font: { family: 'Be Vietnam Pro', size: 9, weight: 'bold' } }
                        }
                    }
                }
            });
        }

        // BIỂU ĐỒ 3B (Slide 11): Phân bố 50k điểm mẫu vào 7 cụm K-Means
        let kmeansChartInstance = null;
        function renderKMeansChart() {
            if (kmeansChartInstance) return;
            const ctx = document.getElementById('chart-kmeans-clusters').getContext('2d');
            kmeansChartInstance = new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: ['Cụm 6 (Manhattan 43,6%)', 'Cụm 0 (Thương mại 36,6%)', 'Cụm 4 (10,8%)', 'Cụm 2', 'Cụm 3', 'Cụm 5', 'Cụm 1'],
                    datasets: [{
                        data: [21823, 18310, 5393, 1861, 1460, 707, 446],
                        backgroundColor: ['#00f0ff', '#00e676', '#a855f7', '#3b82f6', '#f59e0b', '#ec4899', '#64748b'],
                        borderWidth: 1,
                        borderColor: '#06080e'
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            position: 'right',
                            labels: { color: '#cbd5e1', font: { size: 9, family: 'Be Vietnam Pro' }, boxWidth: 10 }
                        }
                    }
                }
            });
        }

        // BIỂU ĐỒ 4 (Slide 12): So sánh Năng lực Phát hiện Bất thường (Z-Score vs Isolation Forest)
        let anomalyChartInstance = null;
        function renderAnomalyComparisonChart() {
            if (anomalyChartInstance) return;
            const ctx = document.getElementById('chart-anomaly-comparison').getContext('2d');
            anomalyChartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: ['Phân tích Đa biến', 'Độ nhạy Sự kiện Cực đoan', 'Khả năng Lọc Báo động Giả'],
                    datasets: [
                        {
                            label: 'Truyền thống (Robust Z-Score)',
                            data: [25, 45, 40],
                            backgroundColor: 'rgba(148, 163, 184, 0.45)',
                            borderColor: '#94a3b8',
                            borderWidth: 1.5,
                            borderRadius: 6
                        },
                        {
                            label: 'AI (Isolation Forest)',
                            data: [95, 90, 85],
                            backgroundColor: 'rgba(255, 0, 85, 0.85)',
                            borderColor: '#ff0055',
                            borderWidth: 1.5,
                            borderRadius: 6
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { labels: { color: '#cbd5e1', font: { size: 10, family: 'Be Vietnam Pro' } } },
                        tooltip: {
                            callbacks: {
                                label: (ctx) => `${ctx.dataset.label}: ${ctx.raw}/100 điểm hiệu quả`
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            max: 100,
                            grid: { color: 'rgba(255, 255, 255, 0.08)' },
                            ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 9 } }
                        },
                        x: {
                            grid: { display: false },
                            ticks: { color: '#cbd5e1', font: { family: 'Be Vietnam Pro', size: 9, weight: 'bold' } }
                        }
                    }
                }
            });
        }

        // BIỂU ĐỒ 5 (Slide 13): Radar So sánh Toàn Diện 4 Bài toán (Truyền thống vs AI)
        let overallRadarInstance = null;
        function renderOverallRadarChart() {
            if (overallRadarInstance) return;
            const ctx = document.getElementById('chart-overall-radar').getContext('2d');
            overallRadarInstance = new Chart(ctx, {
                type: 'radar',
                data: {
                    labels: [
                        'Dự báo Nhu cầu (Accuracy)',
                        'Tối ưu Không gian Điều phối',
                        'Khai phá Quy luật Giờ x Vùng',
                        'Phát hiện Dị biệt & Gian lận',
                        'Tốc độ Cân bằng Cung Cầu'
                    ],
                    datasets: [
                        {
                            label: 'Phương pháp Truyền thống',
                            data: [55, 20, 30, 40, 35],
                            borderColor: '#94a3b8',
                            backgroundColor: 'rgba(148, 163, 184, 0.2)',
                            pointBackgroundColor: '#94a3b8'
                        },
                        {
                            label: 'AI & Khai phá Dữ liệu Uber',
                            data: [85, 95, 88, 92, 90],
                            borderColor: '#00f0ff',
                            backgroundColor: 'rgba(0, 240, 255, 0.25)',
                            pointBackgroundColor: '#00f0ff',
                            pointBorderColor: '#fff'
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { labels: { color: '#cbd5e1', font: { size: 10, family: 'Be Vietnam Pro' } } }
                    },
                    scales: {
                        r: {
                            angleLines: { color: 'rgba(255, 255, 255, 0.1)' },
                            grid: { color: 'rgba(255, 255, 255, 0.08)' },
                            pointLabels: { color: '#cbd5e1', font: { size: 9, family: 'Be Vietnam Pro', weight: 'bold' } },
                            ticks: { display: false, max: 100, min: 0 }
                        }
                    }
                }
            });
        }

        // Initialize First Slide UI
        updateSlideUI(0);
    </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated upgraded index.html (v3.0) with {len(html_template)} characters successfully!")
