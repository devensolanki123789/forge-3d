# Forge Media Tools (installed 2026-12-24, Rs0)
Disk: 144GB free before install.
1. FFmpeg 9.1 system (/usr/bin/ffmpeg) verified.
2. HyperFrames 0.10.68 (HeyGen open-source HTML-to-video, Apache-2.0) at ~/workspace/tools/media-node/node_modules/.bin/hyperframes; doctor OK (Node 24, ffmpeg); note /tmp small, set HYPERFRAMES_EXTRACT_CACHE_DIR to workspace for long renders; headless Chrome downloads on first render.
3. Remotion 4.0.551 (@remotion/cli + remotion + react) at ~/workspace/tools/remotion-test; CLI verified. Licence: free individuals/small teams, company licence beyond.
4. Remotion Skills: official remotion-dev/skills cloned ~/workspace/tools/remotion-skills (14 SKILL.md: best-practices, create, markup, studio, render, captions, maps, elements, interactivity, multimedia, saas, docs, license, upgrade). Install in project: npx remotion skills add.
5. GSAP 3.15.1 at ~/workspace/tools/media-node (npm gsap).
6. Piper TTS 1.9.2 in ~/workspace/tools/venv; voice en_US-lessac-medium (61MB) ~/workspace/tools/piper-voices; test wav generated 1.66s verified.
7. faster-whisper 1.2.1 in venv, import OK (model downloads on first use, tiny/base recommended CPU).
8. auto-editor 31.13.0 in venv, --version verified.
Python: venv ~/workspace/tools/venv (Python 3.12). Node v24.22.1.
