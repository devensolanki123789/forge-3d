# Forge 3D — Technical Architecture & Implementation Roadmap
Researched 2026-12-24 from KNOWLEDGE-BASE.md, MASTER-STUDIO.md, TRAINING.md + official/primary sources.
Status labels: RESEARCH (studied only) / PROTOTYPE (built, untested on user device) / TESTED (automated or user-verified) / PRODUCTION (live, relied upon).

## 0. Constraints that decide everything
- User: iPhone 14 + Android, NO PC. Budget Rs0. No paid tool/model/hosting without explicit approval.
- Muse cloud computer (checked 2026-12-24): 4 CPU, ~8GB RAM, NO GPU (no nvidia-smi), 145GB free disk, ffmpeg+python3 present, Blender NOT installed. => Heavy AI 3D models (TripoSR/SF3D/Hunyuan) CANNOT run here at usable speed; CPU inference exists for SF3D but is slow/impractical for interactive use. Cloud GPU = paid or free-tier with limits/queues (HF Spaces) — treat as optional accelerator, never a dependency.
- Current Forge: single-file browser Three.js procedural generator, live on GitHub Pages (devensolanki123789.github.io/forge-3d), GLB/OBJ/PNG export, scene presets, camera presets, triangle budget 10K-10M (LOD preview capped), Movie Studio + Director Mode in progress. Status: PROTOTYPE live (not yet user-verified end-to-end on iPhone).
- Honest ceiling: composition/camera/lighting/physics-feel/reveal format achievable; Cycles/RenderMan photorealism and AI-video detail are NOT, on phone or this cloud box.

## 1. Architecture (modular, preview-first)
```
User prompt (phone browser)
  -> [Director layer: Muse / in-app parser] classification, Creative Bible, story, storyboard shot records
  -> [Scene graph JSON] USD-inspired: prims, references to assets, variants, overrides (layers)
  -> [Asset layer] procedural builders (Three.js) + CC0 library (Poly Haven/ambientCG/Kenney) + optional AI image-to-3D (external)
  -> [Animation layer] procedural rigs/poses, camera presets, cloth verlet, rigid-lite, particles, water buoyancy
  -> [Render layer] phone: WebGL realtime 9:16 record; cloud: headless frames + ffmpeg assembly 16:9
  -> [Audio layer] WebAudio music/SFX, speechSynthesis dialogue preview, subtitles WebVTT
  -> [QA layer] automated checks + score, per-shot revise loop
  -> [Tracking layer] Kitsu-lite: shots/assets/tasks/status in project JSON + Git versioning
```
Design rules borrowed: Blender Studio edit-centric loop (edit/storyboard first, shots built from edit, playblast->review->render->approve; versionless filenames, Git snapshots); OpenUSD composition (references = asset reuse without copying, variants = costume/LOD/damage, payloads = lazy-load heavy geometry, overrides = per-shot changes without editing asset); Pixar in a Box department order (story->layout/camera->animation->effects->lighting->render); glTF 2.0 as runtime/export format (PBR metallic-roughness, skins <=4 influences/vertex, node TRS + morph animation, metres, +Y up).

## 2. Licence table (commercial verdicts — recheck before integrating; not legal advice)
| Resource | Licence | Commercial? | GPU / notes |
|---|---|---|---|
| TripoSR (code+weights) | MIT | YES unrestricted | ~6GB VRAM default (4.2GB chunked), 512px in, vertex colours, bake-texture for UV GLB. Best AI candidate IF GPU appears. |
| Stable Fast 3D | Stability Community | YES if revenue <=$1M/yr + register; enterprise above | ~6-7GB VRAM, UV-unwrapped PBR-ish, gated HF weights. |
| Hunyuan3D-2.0 / 2.1 | Tencent Hunyuan Community | CONDITIONAL: not EU/UK/South Korea; >1M MAU needs separate licence; no training other models on outputs; disclose provider if service | 2.0: 6GB shape/16GB +texture. 2.1: 10GB shape/29GB +texture (PBR). India use appears permitted under terms as researched. |
| Objaverse 1.0 | ODC-By (collection); per-object CC | FILTERED ONLY: CC0 3.5K + CC-BY 721K usable with credit; CC-BY-NC(-SA) ~77K excluded; SA conditions | Dataset licence != object licence. Never bulk-train/ship unfiltered. |
| Objaverse-XL | Mixed, parts non-commercial/approval | NO (unfiltered) | 10M+; licence breakdown incomplete. |
| ShapeNet / ModelNet | Non-commercial research/education, gated | NO | Reference/research only. |
| Mixamo | Adobe royalty-free terms | YES in projects/games/films; NO redistributing raw character/animation files | Free Adobe ID; auto-rig humanoids; FBX. Browser-only workflow. |
| CMU Mocap DB | Research-oriented terms | CHECK per use | Motion reference; prefer Mixamo for shipping. |
| Poly Haven / ambientCG / Kenney | CC0 | YES, no credit, redistribute allowed | HDRIs/textures/models (Poly Haven API free), PBR materials, stylized kits. Primary asset source. |
| Blender / Flamenco / Kitsu / OpenUSD / glTF / MaterialX / OpenEXR / OCIO / OIIO / OpenVDB / FFmpeg / OpenTimelineIO / ComfyUI / diffusers / PyTorch | GPL/Apache/MIT/BSD-family (per project) | YES with licence compliance (GPL code obligations if redistributing modified code) | Blender GPL: outputs are user's; shipping modified Blender code triggers GPL. FFmpeg build-dependent (LGPL/GPL components). |
| Sketchfab / Fab / BlenderKit / OpenGameArt / Freesound | Per-asset | CHECK EACH | Default assume credit/restrictions until verified. |
| Unreal / Unity | Proprietary EULA/royalty tiers | Conditional | Not needed for Forge web; reference for cinematics/sequencer patterns only. |

## 3. Feature plan (what / source / implementation / tools / where / cost / limits / test)
1. Director prompt engine — Master Studio + Pixar in a Box. In-app slot parser + Muse planning; classification chips, Bible, story %, shot records. Browser+Muse cloud. Free. Limit: rule-based in-app; deep planning needs Muse. Test: robot+girl prompt yields bible+storyboard; benchmark 6-shot robot/flower. Status PROTOTYPE.
2. Scene graph (USD-lite JSON) — OpenUSD. Prims/references/variants/overrides/payload lazy-load in JS; export GLB now, USDA text later. Browser. Free. Limit: not full USD compliance. Test: change variant costume, shot override doesn't mutate asset. RESEARCH->build next.
3. Procedural asset builders — Blender manual/modifiers + TRAINING patterns (module+array, scatter, heightmap, bevel, aging). Three.js kits, triangle-budget scaling, merged draw calls. Browser. Free. Limit: stylized, not sculpted realism. Test: preset triangle targets +-20%, draw calls, iPhone FPS. PROTOTYPE/TESTED in Node harness for counts.
4. CC0 asset library — Poly Haven/ambientCG/Kenney. Curated manifest with licence metadata per asset; fetch HDRI/textures/models at runtime or bundle small set. Browser+GitHub. Free. Limit: download size on mobile data; cache. Test: licence file present per asset; offline fallback procedural. RESEARCH.
5. AI image-to-3D (optional) — TripoSR first (MIT), SF3D second, Hunyuan quality tier. External: HF Spaces free demo / future GPU; Muse cloud CPU only as slow batch experiment. Free tiers limited/queued; paid GPU needs approval. Limit: single-image backsides invented, topology not production-clean, no rig. Test: one concept image -> GLB -> Forge import -> QA score. RESEARCH (blocked on GPU).
6. Character consistency + rigs — Mixamo/Unreal skeletal/Blender rigging. Identity-lock records; procedural humanoid/robot/girl builders with named joints, pose library, expression morphs (eyes/brows/mouth), state tracking. Browser. Free. Limit: not mocap-grade; Mixamo raw files can't be redistributed in Forge downloads. Test: same CHR across 6 shots screenshot diff; joint limits. PROTOTYPE.
7. Animation system — Blender animation, Higgsfield camera language. Keyframe easing, anticipation/follow-through presets, camera presets (crash zoom/orbit/bullet/FPV/dolly-zoom...), one move per shot, speed ramps. Browser. Free. Test: preset moves measured (degrees/distance), 9:16 record. PROTOTYPE.
8. Physics/VFX-lite — Blender simulation/Houdini concepts. Verlet cloth, rigid-lite debris, particles, wave water+foam+buoyancy constraint, god rays, fog; cheap approximation chosen by budget. Browser. Free. Limit: no true FLIP/cloth self-collision. Test: cloth stable 60s, buoyancy follows wave, FPS cap. PROTOTYPE.
9. Lighting/look — RenderMan/ACES/OCIO concepts, Poly Haven HDRI. Lighting rigs (golden/blue-night/neon/soft pastel/high-contrast/studio), ACES-ish tonemap in shader, colour script per sequence. Browser. Free. Limit: no GI/path tracing. Test: same scene 4 rigs screenshots. PROTOTYPE.
10. Movie assembly — FFmpeg/OpenTimelineIO/WebVTT/DaVinci concepts. In-browser shot sequence + MediaRecorder WebM; cloud ffmpeg concat/grade/subtitle burn for final MP4 when needed. Browser+Muse cloud. Free. Limit: iOS MediaRecorder/codec quirks — verify on iPhone; WebM may need conversion for Instagram. Test: 30s benchmark export plays, audio sync +-100ms. PROTOTYPE, iOS unverified.
11. Audio — Audacity/Freesound/Pixabay (per-asset licence). WebAudio procedural music/SFX, speechSynthesis dialogue preview, voice profile lock, WebVTT subtitles. Browser. Free. Limit: TTS quality/voice consistency; recorded voice later. Test: dialogue timing vs subtitles. PROTOTYPE.
12. QA gates — Blender Studio convention checks + Master QA weights. Automated: triangle/draw-call budgets, missing textures, scale/pivot, character identity params, shot continuity fields, export parse-back (GLB re-import triangle count). Browser+Node harness on cloud. Free. Test: seeded defects caught. PARTIAL TESTED (counts/export parse).
13. Production tracking (Kitsu-lite) — Kitsu/Flamenco/Blender Studio. Project JSON: assets/shots/tasks/status/versions; Git commits as version control; render queue = shot list with states (Flamenco-lite on cloud CPU for frame renders if headless WebGL/Blender added). Browser+GitHub+Muse cloud. Free. Limit: single-user; no real farm. Test: shot status survives reload/export-import. RESEARCH.
14. Blender headless backend (future) — Blender Python API. Install Blender on Muse cloud (CPU): asset cleanup, retopo/decimate, UV bake, Eevee/Cycles CPU stills, GLB/USD export. Cloud. Free software; CPU renders slow (minutes/frame Cycles). Test: procedural GLB -> Blender -> cleaned GLB roundtrip. RESEARCH (not installed; ~8GB RAM limits scene size).
15. Game export — glTF/Unreal/Unity patterns. GLB with PBR/skins/animation, LOD variants, collision proxy boxes, triangle budgets per platform. Browser. Free. Test: import into Godot/Three viewer, animation plays. PROTOTYPE.

## 4. Phased roadmap (Rs0, phone-first)
- Phase 0 DONE/LIVE: procedural generator, scenes, camera, triangle budget, GLB export, GitHub Pages. (PROTOTYPE)
- Phase 1 Director+Movie: Bible/storyboard/shot records, robot+girl, benchmark 30s vertical, QA panel, Kitsu-lite tracking JSON. Exit test: benchmark passes consistency/assembly on iPhone.
- Phase 2 Scene graph + CC0 library: USD-lite references/variants/overrides, Poly Haven HDRI/texture manifest with licences, aging materials, scatter/water/cloth polish. Exit: Style C scene rebuilt from referenced assets, variant swap works.
- Phase 3 Animation depth: pose/expression library, lip-sync timing from dialogue, cloth/hair secondary, camera continuity (180 rule checks). Exit: 3-5 min short animatic-to-playable with 2 characters/2 locations.
- Phase 4 Cloud backend: Blender headless cleanup/bake/render stills, ffmpeg final MP4 assembly, project folder structure 00-18 in repo. Exit: shot rendered on cloud, assembled MP4 delivered to phone.
- Phase 5 AI 3D optional: TripoSR via free HF Space/manual route first; self-host only if free GPU access appears; SF3D/Hunyuan behind licence flags. Exit: image->asset->QA->scene with licence record.
- Phase 6 Longer films/games: multi-scene continuity database, game asset LOD/collision export, episodic reuse. Only after short-film benchmark + user device tests pass.

## 5. Failure modes & mitigations
Phone WebGL memory crash at high triangles -> LOD preview caps, payload lazy-load, budget warnings. iOS recording codec -> cloud ffmpeg conversion. AI mesh ugly backside/topology -> concept-only label, cleanup pass, never production-ready claim. Licence contamination -> per-asset licence metadata, CC0-first, NC filter. Character drift -> identity lock + QA compare. Scope explosion -> preview-first, per-shot revise, phase exit tests. Free-tier disappearance -> procedural core never depends on external AI/hosting beyond static Pages.

## 6. Top decisions
1. Procedural Three.js core stays; AI 3D is optional accelerator (no GPU here, Rs0).
2. TripoSR is first AI candidate (MIT); Hunyuan quality but conditional licence + 16-29GB VRAM; SF3D middle.
3. CC0-only asset ingestion by default (Poly Haven/ambientCG/Kenney); Objaverse filtered CC0/CC-BY only; ShapeNet never commercial.
4. USD-inspired scene JSON now, real USD export later via Blender.
5. Edit-centric Kitsu-lite tracking + Git versioning; Flamenco only as cloud queue concept.
6. glTF/GLB is the interchange truth; PBR metallic-roughness everywhere.

## Blueprint addendum (Deven, 2026-12-24)
Vision: browser virtual 3D production studio from prompt/image/reference video. Orchestrator -> Director/Character/World/Animation/Audio/Camera-VFX agents -> project DB -> 3D scene engine -> rendering -> video editor -> MP4/GLB/USD -> QC loop -> export.
Stack recommendation: React/Next/Tailwind, Three.js/R3F, Python FastAPI, Supabase/Postgres+Storage+Auth, LangGraph, Blender Python, Cycles/Eevee, FFmpeg, GitHub, Vercel, Colab/Codespaces. Current Forge = single-file Three.js on GitHub Pages (Rs0, no backend yet); migrate when backend needed.
AI models: Hunyuan3D, TripoSR, Stable Fast 3D, FLUX/SD, DWPose/OpenPose, Rigify, MediaPipe, Piper TTS, Rhubarb lip-sync, FFmpeg, Blender Python. Licences/hardware differ; not all run in browser/mobile.
UI: dashboard (New Project, Text/Image to 3D, Character Studio, World Builder, Animation Studio, Movie Studio, Asset Library, Render Queue, Export Center); Movie workspace left assets/center viewport/right properties/bottom timeline/top prompt+render/Director chat.
MVP: prompt, scene breakdown, scene preview, editable storyboard, animated preview, project JSON export. Scene record: id/description/duration/characters/environment/camera angle+movement/lighting/dialogue/animation/assets/render status. Modules: Dashboard/Project/Prompt/Storyboard/Asset/Character/Environment/Timeline/Viewport/Render Queue/Export. Adapters: Hunyuan/TripoSR/Blender/MediaPipe/FFmpeg/Supabase/TTS/render services.
Versions: v0.1 prompt/storyboard/editable/preview/camera/export; v0.5 AI characters/environments/consistency/voice-lipsync; v1.0 multi-scene shorts/automated render/audio-lighting-VFX/final export.
