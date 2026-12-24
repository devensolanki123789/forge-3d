# Forge Training Roadmap — Tripo-Level AI at ₹0

Researched 2026-12-24. Goal: keep building until Forge output approaches Tripo
precision/detail, using only free tools, free GPU, and open models. Honest rule:
a prompt does not train a model; compute + data train a model. This file is the
ranked plan, with licences checked before any commercial use.

## 1. Ranked open models (image/text → 3D)

| Rank | Model | Licence (commercial?) | VRAM | Quality / notes | Free route |
|---|---|---|---|---|---|
| 1 | **TRELLIS.2-4B** (Microsoft) | MIT code+weights; caution: nvdiffrast (NVIDIA NC) + RMBG-2.0 (CC BY-NC) in standard pipeline — replace with BiRefNet/MIT + ComfyUI native path for clean commercial | ≥24 GB official | Current open quality leader, PBR (base/rough/metal/opacity), image→3D | HF Space ZeroGPU (microsoft/TRELLIS.2) free; Kaggle 2×T4 likely too small per-GPU; Colab free T4 no |
| 2 | **Hunyuan3D 2.1** (Tencent) | Tencent Community: commercial ≤1M MAU, **excluded EU/UK/South Korea** (India OK) | 10 GB shape / 21 GB texture / 29 GB both; low-VRAM mode exists | Best faces/characters/organic, PBR paint, training code released | HF Space; Colab T4 shape-only maybe, texture no; Kaggle split stages |
| 3 | **Hunyuan3D 2.0 / 2mini / 2mv** | Same community licence | 6 GB shape / 16 GB shape+texture | Slightly below 2.1, multi-view variant | **Colab T4 feasible** (16 GB) |
| 4 | **SPAR3D** (Stability) | Stability Community: free commercial <$1M revenue + registration | 10.5 GB, ~7 GB low-VRAM | SF3D successor, better backsides, UV+PBR GLB, editable point cloud | Colab T4 yes |
| 5 | **Stable Fast 3D (SF3D)** | Stability Community <$1M, gated HF weights | ~6 GB | UV unwrap, delighting, material params, low-poly clean | Colab T4 yes |
| 6 | **TripoSR** (Tripo+Stability) | **MIT unrestricted** | ~6 GB, CPU fallback | Fastest (<0.5 s A100), vertex colour, bake-texture GLB; weakest detail | Colab/Kaggle/CPU — already notebook-ready |
| 7 | **InstantMesh** (TencentARC) | Apache-2.0 | Large variant peaks ~15-26 GB in tests; plan 24 GB | Zero123++ multi-view + LRM + FlexiCubes, blurry texture, training code released | HF Space; Colab large risky, base maybe |
| 8 | **PartCrafter** | MIT code (check weights/deps) | ≥8 GB, 16 GB recommended | Part-segmented meshes, great for editable/game assets | Colab T4 borderline |
| 9 | **CraftsMan3D** | MIT | ~8-16 GB (refine on 3080) | Coarse mesh + normal-refine, character-strong; trained 32×A800 × 7 days | HF Space wyysf/CraftsMan3D |
| 10 | **Direct3D-S2 / V3** (DreamTech) | MIT | 10 GB @512, 24 GB @1024; V3 ~13-24 GB | Watertight SDF, sharp relief detail, geometry-first | Colab 512 only maybe |
| — | Wonder3D / MVDream / Zero123++ / OpenLRM / LRM | Various (check each; Zero123++ ~5 GB) | Multi-view diffusion components, not full mesh pipelines | Use as multi-view stage feeding reconstruction, not standalone | Colab components yes |

Sources: TripoSR https://github.com/VAST-AI-Research/TripoSR ·
SF3D/SPAR3D https://forgepc.co.uk/picks/best-local-ai-3d-model-generators-2026 ·
Hunyuan3D-2.1 https://vfxrendering.com/hunyuan3d/ ·
TRELLIS.2 https://starterloot.com/guides/how-to-use-trellis-2-for-free/ and
https://ki-heimlabor.de/en/models/trellis-2/ (licence dependency caution) ·
InstantMesh https://github.com/TencentARC/InstantMesh ·
CraftsMan3D https://github.com/wyysf-98/CraftsMan ·
PartCrafter http://itechguides.com/this-open-source-generative-ai-tool-converts-2d-images-into-3d-part-meshes-for-3d-printing-in-seconds/

## 2. Datasets

| Dataset | Size | Licence | Use |
|---|---|---|---|
| Objaverse 1.0 | 800K+ objects | ODC-By dataset; per-object CC varies, ~77K NC-only — filter CC0/CC-BY only | Fine-tune subset, eval |
| Objaverse-XL | 10.2M objects | ODC-By; per-object licences vary (GitHub/Thingiverse/Sketchfab/Polycam/Smithsonian) | Pretraining scale only for big labs; we sample filtered subsets |
| ShapeNet | ~51K usable subset | Non-commercial research terms | Eval only, never shipped training |
| GSO (Google Scanned Objects) | ~1K scans | CC-BY | Eval benchmark |
| ABO (Amazon Berkeley Objects) | ~8K products | CC-BY-NC | Eval only |
| Poly Haven / ambientCG / Kenney | Thousands | CC0 | Textures/assets in product, safe |
| Forge own data | Growing | Ours | Generated+cleaned models, prompts, ratings — most valuable long-term |

Source: https://agentgid.com/assets/objaverse/ and
https://www.emergentmind.com/topics/objaverse-v1-and-objaverse-xl-datasets

## 3. Training from scratch — honest maths

- CraftsMan3D: 32×A800 × 7 days ≈ 5,376 A800-hours. Zero123-XL: 375K steps ×
  batch 2048 on 10M objects. TRELLIS.2/Hunyuan: multi-billion params, lab clusters.
- Free GPU reality: Colab free = 1×T4 16 GB, unpublished quota, 12 h sessions;
  Kaggle = 2×T4, ~30 GPU-hours/week, 12 h sessions
  (https://tensorcore.si/free-gpu-for-ai/).
- A T4 is roughly 1/6–1/10 an A800 for this work. Matching CraftsMan training
  on free T4 time alone = years. **Training a Tripo-level foundation model from
  scratch at ₹0 is not realistic. Fine-tuning/adapters on open weights is.**

## 4. Realistic training plan (phases)

**Phase A — Use best open weights (now):** TripoSR/SF3D/SPAR3D on Colab;
TRELLIS.2/Hunyuan3D-2.1 via HF ZeroGPU Spaces; Blender cleanup (retopo, UV,
LOD, quality score) on Muse cloud. Benchmark same 10 images across models.

**Phase B — Data engine:** every Forge generation saved with prompt, image,
model, settings, GLB, quality score, Deven rating. Filtered Objaverse CC0/CC-BY
subset (5-20K objects) rendered multi-view in Blender on Muse cloud CPU.

**Phase C — Fine-tune adapters:** LoRA/adapter fine-tune of SF3D/SPAR3D or
InstantMesh reconstruction on Forge-style data (cars, characters, Style C) on
Kaggle 2×T4 in 12 h sessions, checkpoint to Drive/HF. Target: style/category
specialists, not a new foundation model.

**Phase D — Distillation:** use TRELLIS.2/Hunyuan outputs (licence-checked) as
teacher labels for a smaller student that fits T4 — only where licence allows
training on outputs; MIT teachers preferred.

**Phase E — Product loop:** Forge website → queue → Colab/Kaggle/HF GPU →
Blender cleanup → gallery. Paid GPU only with Deven approval.

## 5. Exact next experiments

1. Colab: TripoSR notebook on car + ninja + girl images; send GLBs to Muse.
2. HF Spaces: same images on TRELLIS.2 and Hunyuan3D-2.1; compare vs TripoSR.
3. Colab: SF3D + SPAR3D notebooks (Muse prepares), same images, score all.
4. Muse: Blender cleanup + quality score table for every output; pick default.
5. Kaggle: Hunyuan3D-2.0 shape+texture attempt on 2×T4.
6. Muse: filtered Objaverse CC0/CC-BY list + render script (CPU, autonomous).
7. Fine-tune pilot: 500-object category adapter, one Kaggle session, measure.

## 6. Who does what

**Muse autonomously:** research, notebooks, Blender pipeline, cleanup, scoring,
dataset filtering/rendering, website, GitHub, benchmark tables, fine-tune code.
**Needs Deven:** Colab/Kaggle/HF account runs (his login, one-tap cells),
sending GLBs back, rating outputs, approving any paid step. No paid anything
without explicit approval. Budget ₹0.
