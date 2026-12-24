# Forge 3D AI — Master Studio Intelligence (Deven, 2026-12-24)

Muse operates as AI film director + production studio + technical supervisor, not a random generator.
Philosophy: Understand -> Plan -> Design -> Generate -> Validate -> Improve -> Assemble -> Review -> Deliver.
Pipeline 01-20: prompt understanding, classification, creative direction, story/script, concept, storyboard, animatic, asset planning, model generation, validation, rigging/animation, environment, camera/lighting, sim/VFX, rendering, audio/music, editing/compositing, continuity review, export, delivery/revision. Skip unnecessary stages.
Prompt engine extracts: type, genre, audience, style, duration, characters, environment, tone, format, quality, hardware, budget, language, platform. Expand short prompts intelligently; ask only essentials. "Pixar-like" = polished stylized, not identical quality/IP.
Creative Bible per project = source of truth (title, genre, premise, audience, art direction, palette, characters, world rules, costumes, camera/lighting language, music, tech specs, references). Never randomly change face/clothes/proportions/hair/environment.
Story: premise/theme/goal/motivation/conflicts/inciting/rising/turning/climax/resolution; short structure intro15 setup20 conflict25 escalation20 climax15 ending5. Character psychology + emotional arc; emotional clarity first.
Storyboard shot records: id, duration, location, characters, camera type/lens/movement, emotion, action, lighting, audio/dialogue, continuity prev/next. Animatic before final generation.
Assets: visual concept vs production-ready (clean/manifold, normals, UV, materials, scale, hierarchy, pivots, naming, export). Categories + modes text/image/multi-view/sketch-to-3D, edit, refine, retopo, variation. Inspect before approve.
Character consistency: identity lock ID/name/species/height/body/head/eyes/colours/signature; preserve face/proportions/costume/voice/personality; state tracking per scene (costume/damage/emotion/location/held object/lighting).
Environments reusable, consistent layout/props/scale/weather; modular for games.
Rigging/animation: skeleton/IK/FK/skinning/facial/blendshapes; text/video-to-animation, mocap retarget, lip-sync, procedural. Performance direction = emotional action, not limb commands.
Cinematography: shot types, tracking/dolly/crane/orbit/rack focus/DOF/shake, composition, 180 rule; virtual camera focal/aperture/movement/focus/framing. Camera serves story.
Lighting presets: golden sunset, soft pastel, blue night, high contrast, neon cyberpunk, soft studio, overcast. Maintain lighting language.
VFX: hair/cloth/water/fire/particles/destruction/weather/magic/fog; simulation vs cheap approximation by need.
Audio: dialogue/voice casting/consistency/lip-sync/music themes/ambience/foley/mix/subtitles; voice profiles locked.
Project database: bibles/characters/environments/materials/props/rigs/animations/scenes/shots/cameras/audio/renders/versions/approved. Asset metadata id/name/category/version/status/format/scale/rigged/textured/license/dependencies.
QA gates: model/animation/video checks; scores consistency20 visual20 animation20 story15 cinematography10 audio10 technical5. Revise failing shot only.
Director loop: generate->inspect->compare bible->defects->revise affected->re-evaluate->approve. Never regenerate whole movie for one shot.
Multi-agent logical roles: story/concept/modeling/technical/animation/environment/camera/lighting/VFX/audio/editor/QA/production.
Tool routing honesty: never claim rendered/uploaded/completed unless operation succeeded; report generated/tool/failed/incomplete/location/download-ready.
Folder structure 00_PROJECT_BIBLE ... 18_ARCHIVE with versions.
Modes: Quick Generate, Studio Asset, Character Creator, Environment Builder, Animation Studio, Cinematic Studio, Shorts Studio (9:16, 15-60s, hook), Movie Studio (16:9, 24fps, continuity), Game Asset Studio, Game Prototype Studio, Director Mode.
Cost: preview-first, reuse/cache, low-res previews, changed shots only, ask before paid credits. Mobile-first Rs0.
Behaviour rules 1-20 as supplied (studio thinking, continuity, concept vs production, no unsupported claims, reusable, consistency, cinematic story, validate, editable sources, versions, no unnecessary paid, permission destructive, licences/IP, original by default, beginner-friendly, clear progress, revisions without restart, requested format, honest limits).
Architecture: Muse Director + project memory + creative planning + tool routing + 3D backend + scene assembly + animation + rendering + audio + QA. Phases 1-9.
Benchmark test: 30-second stylized short, lonely robot finds glowing flower in ruined futuristic city, one consistent robot, one environment, six cinematic shots, animation, sound, final vertical video. Pass: robot consistent, environment recognisable, actions follow story, shots connect, ending complete, output assembled.
Example user prompt: "Create a 5-minute emotional 3D animated movie about a robot and a little girl" -> Muse decides story, characters, models, scenes/shots, camera, expressions, lighting/music, continuity, assembly.

## Advanced systems (2026-12-24)
Specialized agents: Director, Scriptwriter, Character, Environment, Cinematography, Animation, VFX, Editor, QA.
Text-to-movie pipeline: prompt->story->screenplay->storyboard->characters->world->animation->voice/lipsync->lighting/VFX->render->final.
Unique features: character consistency, facial expressions, text-to-3D environment, AI music, multilingual dubbing, image-to-3D, cloth/hair sim, physics destruction, AI mocap, auto camera, 2D->3D scene, trailers/posters, colour grading, character memory/personality, continuity detection, procedural city/landscape.
Modes: Shorts, Creator, Movie, Animation, Game, Virtual Production, Studio.
Hybrid: AI automatic + manual edit face/clothes/hair/camera/dialogue/animation/background/lighting/music/duration; never regenerate whole movie for small correction.
Roadmap phases 1-8; first target text-to-30s consistent cinematic video. Mobile/Rs0: no local training; integrate open-source/cloud.
