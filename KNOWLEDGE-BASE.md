# Forge 3D Studio Knowledge Base (Deven, 2026-12-24)
Study official docs/research/pipelines/standards as references. Reading docs != proprietary access. Distinguish research/prototype/tested/production-ready. Check licence+GPU before integrating any model/dataset/asset.
1 Pixar/studio: khanacademy.org/pixar, pixar.com/openusd, github PixarAnimationStudios/OpenUSD, openusd.org, renderman.pixar.com, graphics.pixar.com, studio.blender.org/tools/pipeline/getting-started, .../operations/kitsu, studio.blender.org/films, flamenco.blender.org, kitsu.cg-wire.com, aswf.io
2 Modelling/automation: docs.blender.org manual+api, developer.blender.org, blender.org features modeling/animation/rendering/simulation/scripting
3 AI 3D: huggingface stabilityai/TripoSR, stabilityai/stable-fast-3d, tencent/Hunyuan3D-2, github tencent/Hunyuan3D-2, Stability-AI/stable-fast-3d, HF spaces/papers, arxiv cs.GR
4 Datasets: objaverse.allenai.org, shapenet.org, modelnet.cs.princeton.edu, allenai/objaverse-xl, HF datasets
5 Rigging/animation: mixamo.com, rokoko.com, cmu.edu graphics animationdatabase, Unreal skeletal animation docs
6 Cinematic/game: Unreal docs+cinematics, docs.unity3d.com, learn.unity.com, gdcvault.com, 80.lv, fxguide.com
7 Formats/materials: khronos.org/gltf, registry.khronos.org/glTF, materialx.org, openexr.com, opencolorio, openimageio, OpenVDB, sidefx houdini docs
8 Assets: polyhaven.com, ambientcg.com, kenney.nl/assets, fab.com, blenderkit.com, opengameart.org, sketchfab.com
9 Audio/video: ffmpeg docs+filters, audacity manual, DaVinci training, opentimelineio, freesound, pixabay sfx, WebVTT
10 AI infra: pytorch docs, HF docs+diffusers, ComfyUI, vllm, anthropic engineering, arxiv
Required analysis per resource: workflow, IO, architecture, asset specs, QC, automation, hardware, integration, licensing, failure modes, limitations -> Forge implementation plan. Priorities: character consistency, reusable assets, editable scenes, cinematic camera, animation, automated QA, multi-scene assembly, audio sync, production tracking, version control, mobile UX, low-cost scalable.
Per feature: what, source resource, Forge implementation, external tools/models, local vs cloud, free vs paid, limitations, test method. Modular phases, consistency, verify outputs.
