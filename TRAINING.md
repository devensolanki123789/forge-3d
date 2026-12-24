# Forge 3D — Training Bible
Learned from Deven's references (2026-12-24): 16 Instagram reels, 9 YouTube playlists,
4 YouTube videos, Higgsfield AI channel. Summaries only; original designs only in Forge.

## 1. What each reference teaches

### Instagram reels
| Reel | Creator | Shows / teaches |
|---|---|---|
| DancUqMskiy | simonzhang.art | Manual Blender scene: one arch+column -> Array/Simple Deform circular colonnade, statue, particle ivy/foliage, Sky Texture light, water flood sim, murky green water material. Lesson: build ONE detailed module, array it; scatter foliage; atmosphere sells realism. |
| DgXPMp_AfR8 | karam.mahaan | "Sunken New York": Claude Code builds plain gray blockout in Blender, Higgsfield renders photoreal underwater city (creature, submarine, fish schools, flooded taxis, bridge, god rays). Lesson: greybox/blockout first, AI/render pass second; split-screen blockout vs final is the signature format. |
| C_jkEUKSbu_ | aiman_samat | Kinetic Rush challenge: character tumbling/propelled down industrial corridor, cloth garment, camera follows, light colour shifts blue->red->yellow. Lesson: rigid-body + cloth on character, tracking camera, colour-script lighting. |
| CzbR0LpvfKh | adwaith_v_m | Shiva statue: wireframe -> rocks/foliage -> mossy stone statue in overgrown temple ruin, sunbeams. Lesson: hero statue + ruin + greenery + god rays; material aging (moss) = realism. |
| DclkIi7pc90 | thevfxlord | Higgsfield Blender plugin: prompt -> Claude MCP builds scene (assets, animation, camera) -> Seedance video render; red Jeep chased by T-Rex, flip + explosion. Lesson: prompt-to-blockout-to-video pipeline; action beat structure (chase, flip, explosion). |
| DcoPVk4sbyK | arjun_patil_vfx | Krishna VFX breakdown: aerial footage + giant 3D figure + temple/flaming pillars + mist + sunset + volumetric rays + grade (Blender+Nuke). Lesson: layer compositing order; scale contrast giant vs landscape. |
| C2j_gFbv57f | dr_shader_ | Courage's Farm viewport vs render: flat farmhouse/windmill -> dramatic sunset, lit windows/tractor. Lesson: same geometry, lighting alone transforms mood; viewport-vs-render reveal. |
| DZp34yigMmr | vfxbynikhil | Cloth sim drapes robe over mannequin (Marvelous-style), cinched waist/hood -> robed figure on cliff, staff, moonlit lake, gothic castle. Lesson: cloth drape sells characters; night scene + distant lit castle. |
| DfWhp1MT2_n | panksharmaofficial | Tripo AI + Blender train scene: AI generates train/bridge/pole/tracks (clean topology), assemble in Blender, final moving train render. Lesson: generate assets separately, assemble scene; asset list from prompt. |
| C95EAeuPWli | akshit.blend | Persian resort interior: gray objects (switch, books, plant, mirror, blinds) assembled -> sunlight through blinds, warm shadows. Lesson: interior = props + window light + shadow patterns (gobo). |
| DbKGGZZx9vY | daybrams | Knight resting by tree, castle in clouds: pose block, terrain sculpt, procedural grass/clover, foliage scatter, ivy, falling petals, mist. Lesson: foreground flowers/petals + misty background = depth. |
| DImGlOdOWeF | diego.vegall | Ship-in-bottle on shore: grayscale -> golden hour colour, water/foam sim surging over bottle, sand burying. Lesson: fluid + foam + wet sand; small subject, big physics. |
| Dc62du8ABba | peanar3d | Rubber duck floats on ocean WITHOUT keyframes: subdivided plane shrinkwraps to waves, duck copies location/rotation of one point (Z-rot locked). Lesson: constrain object to surface point = free buoyancy for boats/buoys/duck. |
| DbYw8uVOiG9 | augx3n | Whale: reference photo -> model, UV unwrap, sculpt barnacles/skin, shader nodes -> whale leaping over meadow, droplets/mist. Lesson: reference-driven organic modelling; surreal context. |
| DLfKpNfyZTH | dost_ae | Mountain landscape tutorial: plane subdivide, sculpt terrain, lake water shader, heightmap peaks, textures, volumetrics, sky, camera animation, colour grade. Lesson: heightmap terrain + volumetric depth + grade. |
| DU6DZJbjO7O | simonzhang.art | Flowing water garden: extruded winding path (bevel+solidify), scatter grass/flowers/rocks, Geometry Nodes colonnade array, vines, HDRI, fog, LiquidGen fluid flow with path as collider, turquoise water + whitewater foam. Lesson: path-driven scene; fluid follows channel; foam sells water. |

### YouTube
- **Blender 3D Advanced Urdu/Hindi** (PLULbDkdbO4tpb7CxUEzq_Pv0CYfK0gGL6): project pipeline chess/headphones/AirPods/car — modelling -> texturing -> lighting/render -> animation -> post. Forge lesson: product turntable + light animation presets.
- **Everything Blender can do** (gHBnw46GvGM): capability map — geometry nodes, FLIP fluids, cloth, rigging, city generator, PBR libraries. Forge lesson: feature checklist breadth.
- **k-mEz54_p90**: title/description mismatch in crawl (creature sculpt vs DaVinci helicopter) — unverified; treat as sculpt/stylized animation reference only.
- **Blender Advanced** (PL4G1DmahnUzimX4Fl3smh8PPnVSHFUQ8j, 100 videos): topology, seamless textures, ocean foam, HDRI lighting, Eevee speed, cloth 2025, dynamic paint (footprints/rain), geo-nodes fracture, vegetation wind, particle wind, fish/bird swarms, cinematic fog, cyberpunk city, huge-scene handling. Forge lesson: performance + procedural systems.
- **Crossmind Introduction** (PLgO2ChD7acqH5S3fCO1GbAJC55NeVaCCp): 7-day basics->modifiers->shading/UV->lighting->aircraft animate. Lesson: modifier stack thinking.
- **Blender with AI course** (4SNCz42_My0, Hindi/Urdu): Blender MCP + Claude/Codex agent builds scenes from prompts; interior/AirPods/cartoon projects. Lesson: prompt -> structured scene graph (Forge's core).
- **AdamArchh timelapse** (3JmEF1AdyXo): archviz landscape, Cycles, grass scatter. Lesson: scatter density near camera.
- **Blender Advance Hindi / Ahad Animates** (PLczqtsQOvnA5nFLHw_BHcTrVROy-AUws4, 100): cinematic car scenes, product ads, cloth, honey liquid, ocean float, graph editor easing, Mixamo combine/retarget, motion tracking VFX, Meshy text-to-3D. Lesson: car/product cinematic presets; easing curves.
- **Blender Bob Advanced Modelling** (PLwjkW59MvCZI20qwtEDIniVwh_PWXxRIJ): hard-surface + CAD conversion. Lesson: bevels, panel gaps, clean topology for vehicles/products.
- **Learn Blender in Hindi / Deepak Graphics** (PL2ksDap3jYZs-YQyaxFTZ7Gs0om2MpMbL, 100): every modifier, camera/DOF/switching, Cycles lights/HDRI, shaders, fluid sim settings, constraints (copy location/rotation), particles/hair, rigging, fog/rain, looping reel animation. Lesson: constraint + modifier vocabulary = Forge feature names.
- **Complete Blender Mega Course** (PLcRlSQlrWYcGzuIA0jUl3l6l8GoX9nFSn): mesh ops, modifiers, reference-image modelling, sculpting, retopology. Lesson: reference proportions before detail.
- **3D Animation Course Hindi/Urdu** (PLNSuDi1DoGJz6sGYaHXgbYNQ_StJpY6m7, 100): PBR/normal maps, 3-point lighting, HDRI, rigging/weight paint/shape keys/constraints, timeline. Lesson: lighting rig + material maps.
- **Zero to Hero 4.4** (PLv8PCdBfk29mD3p0TC9ViRMgymi85MN6L): quad topology, PBR + colour theory, hard-surface product workflow, HDRI hacks, 3-point lighting, turntable loop, UV bake/export, render settings. Lesson: export-ready quality bar.
- **Higgsfield AI channel** (@higgsfieldai): AI filmmaking workflows — camera-control presets, character consistency across shots, Blender+AI blockout-to-video, commercials/short films, "perfect realism in 3 steps", credit-saving iteration. Lesson: preset camera language + consistency rules (below).

## 2. 3D modelling patterns
1. **Blockout first**: gray primitives at correct scale/proportions, camera locked, then detail. Every pro reel shows grey -> final.
2. **One module, arrayed**: arch->colonnade, pillar->walkway, building->city, tree->forest (instancing = detail without cost).
3. **Scatter systems**: ivy, grass, clover, flowers, rocks, petals — density falloff, random rotation/scale/colour. Foreground scatter + misty background = depth.
4. **Heightmap terrain**: sculpted/displaced plane, layered materials (grass/rock/sand by height+slope), water plane at level.
5. **Aging materials**: moss, rust, murk, wetness, dust — procedural noise masks; clean = fake.
6. **Hard-surface**: bevel every edge (catches light), panel gaps, greebles; quad topology, subdivision.
7. **Organic**: reference proportions, sculpt detail (barnacles, wrinkles), asymmetry.
8. **Asset assembly**: generate parts separately (train, bridge, tracks), assemble with correct pivots/grounding; contact shadows.
9. **Scale contrast**: giant statue/titan vs tiny human/landscape; foreground framing objects.
10. **Viewport-vs-render reveal**: clay/wireframe -> colour/lighting is the viral format itself.

## 3. Physics patterns
- **Cloth**: drape robe/cape/flag over body; pin points, wind flutter, cinch. Browser: verlet cloth grid, cheap and convincing.
- **Rigid body**: tumbling character, falling debris, Jeep flip, explosion chunks; gravity, bounce, friction, sleep.
- **Particles**: ivy/foliage scatter, dust, petals, sparks, rain, snow, fish/bird swarms (boids), foam.
- **Fluid/water**: ocean waves + foam, flowing channel water, flood interior, honey viscosity, splash droplets. Browser: animated wave surface + foam shader + particle spray (not true FLIP).
- **Buoyancy constraint**: object copies height+tilt of wave surface at its point (duck/boat) — zero keyframes.
- **Destruction/fracture**: geo-nodes fracture, crater dust, building collapse chunks.
- **Dynamic paint**: footprints, rain ripples, wet trails on ground.
- **Vegetation wind**: vertex-shader sway by height, gust noise.
- **Soft body / jiggle**: secondary motion on character parts, camera shake on impact.

## 4. Animation + camera (Higgsfield language)
Camera presets to implement as one-tap moves (name them in prompt AND UI):
- Push/pull: Dolly In/Out, Super Dolly, Dolly Left/Right, Aerial Pullback
- Zoom: Zoom In/Out, **Crash Zoom In/Out**, Rapid Zoom, **Dolly Zoom** (vertigo), YoYo Zoom
- Around: **360 Orbit**, Arc Left/Right, Lazy Susan (product), **Bullet Time** (freeze + orbit)
- Vertical: Crane Up/Down, Jib, Tilt Up/Down, Overhead
- Action: **FPV Drone**, Car Chasing/Grip, Road Rush, Handheld, Hero Cam, Snorricam (body-locked), Robo Arm, Whip Pan, Through Object, POV
Rules: ONE main move per clip; name move first in prompt; keep lens/lighting/character identical across matching shots; bold moves (crash zoom, bullet time) once per video for punch; speed ramps (slow-mo on impact).
Character motion: anticipation -> action -> follow-through; ease in/out (graph editor); root motion; cloth/hair secondary; camera tracks subject with lag; impact = shake + dust + sound beat.

## 5. Prompt structure for precise prompt-to-scene/video
```
[Camera move preset] + [Subject: who/what, colours, materials, scale]
+ [Action: one clear verb + speed] + [Setting: place, time, weather]
+ [Lighting: golden hour / neon night / fog / god rays]
+ [Style/lens: cinematic, anamorphic, 35mm, shallow DOF]
+ [Mood]  (settings, not prompt: 9:16 or 16:9, duration 5s, triangle budget)
```
Example: "Crash zoom in on a red superbike landing in a puddle, water splashing
outward, neon city street at night, cinematic rim light, anamorphic lens,
high-energy mood. (9:16, 5s)"
Forge parser should extract each slot, show it back as editable chips, and warn
on conflicting moves (dolly in + out) or two main actions.

## 6. Forge 3D feature list — ranked impact x feasibility (browser Three.js)
### Tier 1 — do now (high impact, feasible)
1. Scene presets from references: flooded colonnade ruin, sunken city, temple statue,
   throne/cliff castle, train bridge, knight meadow, mountain lake, garden water path,
   megacity, titan jungle. (procedural kits: terrain, water, scatter, sky, fog)
2. Blockout->Reveal transition (clay/wire -> colour/lighting sweep) + split-screen compare.
3. Camera preset system (dolly, crash zoom, orbit, bullet time, FPV, crane, dolly zoom,
   whip pan, handheld) with easing + speed ramp; record 9:16/16:9 video.
4. Prompt slot parser + chips (camera/subject/action/setting/lighting/style) + conflict warnings.
5. Scatter engine (grass/flowers/rocks/ivy/petals, instanced, density by triangle budget).
6. Water: wave surface + foam edge + buoyancy constraint for boat/duck/buoy; rain + ripples.
7. Particles: dust, petals, sparks, snow, embers, god-ray cones, fog layers.
8. Lighting rigs: golden hour, sunset, neon night, moonlit, interior window gobo, 3-point studio; HDRI-style gradient sky.
9. Cloth verlet: cape/flag/robe/banner with wind.
10. Rigid-body-lite: falling debris, tumbling crates, explosion chunks, crater dust.
### Tier 2 — next
11. Boids swarms (fish/birds/butterflies), vegetation wind shader, dynamic-paint footprints/wet trail.
12. Character action poses + simple rigged animation (run, roar, fight, tumble) with secondary cloth.
13. Product/car cinematic presets (turntable loop, light sweep, car chase cam, road rush).
14. Interior kit (room, blinds light, props) and archviz scatter.
15. Aging material system (moss/rust/wet/dust noise masks) + PBR procedural textures.
16. Fracture/destruction of walls/props into chunks.
### Tier 3 — hard / later
17. True fluid sim (SPH-lite in worker), sculpting brushes, retopology, UV bake, motion tracking,
    multi-shot sequence editor with character consistency locks.
Honest ceiling: browser procedural Three.js can match composition, camera, lighting,
physics feel and reveal format; it cannot match Cycles photorealism or AI-video detail.
Triangle budget (10K-10M) scales scatter/segments; phone = reel mode, PC = render mode.
