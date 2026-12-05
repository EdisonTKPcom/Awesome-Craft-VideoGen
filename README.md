<div align="center">

# Awesome Craft VideoGen [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.

<img src="assets/craft-videogen.svg" alt="Pixel-art workshop with a film-strip of frames, a timeline and a playback board on a workbench, labelled CRAFT VIDEOGEN" width="100%">

![Tools](https://img.shields.io/badge/tools-41-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-297.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-VideoGen?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-VideoGen?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen/commits/main)

</div>

Open-source tools can now cover a large part of a local video-generation workflow: open text-to-video and image-to-video models, portrait-animation methods, ComfyUI video node packs and frontends, video LoRA trainers, frame interpolation and upscaling, acceleration libraries, and evaluation benchmarks. Still-image models and UIs, including ComfyUI itself, are listed in Awesome Craft ImageGen; some of those UIs also appear in Awesome Craft Agents. Video editors, FFmpeg, Remotion, subtitles and screen recording are listed in Awesome Craft Video. Traditional video editors are listed in Awesome Craft Creative. This list does not include NSFW-focused tools, or deepfake and face-swap tools built for impersonation. The portrait-animation tools below are listed because they are widely used open methods for animating a face from a driving video or from speech, not as face-swap tools, and they require the informed consent of the person depicted. Every GitHub entry below was checked on 2026-11-17. Check each project's code licence and, separately, the licence of any model weights you download. Some model weights use a custom community licence with territorial limits; those cases are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Open text-to-video and image-to-video models](#open-text-to-video-and-image-to-video-models)
- [Avatar and talking head](#avatar-and-talking-head)
- [Frontends and workflows](#frontends-and-workflows)
- [Video LoRA training](#video-lora-training)
- [Interpolation and upscaling](#interpolation-and-upscaling)
- [Acceleration](#acceleration)
- [Evaluation](#evaluation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">41</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">297.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">36.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">8/41</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-17. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-17. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-17. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">297.9k</span>) and combined forks (<span class="ev-est">36.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (41 of 41 entries for stars, 41 of 41 for forks).
- Pushed in the last 30 days (<span class="ev-est">8/41</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-18. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Open-Sora</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">29.9k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Video2X</b></td><td>Interpolation and upscaling</td><td align="right"><span class="ev-fact">22.8k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>LivePortrait</b></td><td>Avatar and talking head</td><td align="right"><span class="ev-fact">19.5k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Wan 2.2</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">18.7k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">5</td><td><b>Wan 2.1</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">17.4k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">6</td><td><b>FramePack</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">17.4k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">7</td><td><b>SadTalker</b></td><td>Avatar and talking head</td><td align="right"><span class="ev-fact">14.2k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">8</td><td><b>CogVideo</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">13.2k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">9</td><td><b>HunyuanVideo</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">12.8k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">10</td><td><b>AnimateDiff</b></td><td>Open text-to-video and image-to-video models</td><td align="right"><span class="ev-fact">12.3k</span></td><td><code>████████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Open text-to-video and image-to-video models" : 182259
    "Avatar and talking head" : 45020
    "Frontends and workflows" : 28400
    "Video LoRA training" : 5546
    "Interpolation and upscaling" : 24957
    "Acceleration" : 9069
    "Evaluation" : 2636
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-22-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-8-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-5-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-3-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-2-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it, and read the licence of any model weights separately from the code. Some weights use a custom community licence with territorial limits, or another non-OSI licence. Repositories with no licence file are also flagged in the entry text.

## Open text-to-video and image-to-video models

Public model repositories and official inference code for text-to-video and image-to-video generation. Code licences and weight licences are often different; custom community licences are flagged in the entry text.

- [Allegro](https://github.com/rhymes-ai/Allegro) - Open video generation model. The repository licence file is Apache 2.0. This snapshot last saw a push on 2025-02-07. Stale: last push 2025-02-07, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/rhymes-ai/Allegro?style=flat-square&label=%E2%AD%90)
- [AnimateDiff](https://github.com/guoyww/AnimateDiff) - Method for turning an existing text-to-image diffusion model into a short video generator by adding a motion adapter. This snapshot last saw a push on 2024-07-17. Stale: last push 2024-07-31, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/guoyww/AnimateDiff?style=flat-square&label=%E2%AD%90)
- [CogVideo](https://github.com/zai-org/CogVideo) - Open video generation models including CogVideoX. The repository licence file is Apache 2.0; check the licence of any model weights you download. The repository was previously published as THUDM/CogVideo. This snapshot last saw a push on 2025-11-04. Stale: last push 2025-11-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/zai-org/CogVideo?style=flat-square&label=%E2%AD%90)
- [EasyAnimate](https://github.com/aigc-apps/EasyAnimate) - End-to-end toolkit for high-resolution and long video generation based on transformer diffusion. This snapshot last saw a push on 2025-03-06. Stale: last push 2025-03-06, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/aigc-apps/EasyAnimate?style=flat-square&label=%E2%AD%90)
- [FramePack](https://github.com/lllyasviel/FramePack) - Official implementation and desktop software for next-frame-prediction video diffusion, aimed at generating longer videos by packing frame context. This snapshot last saw a push on 2025-10-16. Stale: last push 2025-10-16, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/lllyasviel/FramePack?style=flat-square&label=%E2%AD%90)
- [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) - Open text-to-video model from Tencent Hunyuan. The licence file is the Tencent Hunyuan Community License, a custom community licence that the file says does not apply in the European Union, the United Kingdom and South Korea. ![Stars](https://img.shields.io/github/stars/Tencent-Hunyuan/HunyuanVideo?style=flat-square&label=%E2%AD%90)
- [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) - Updated HunyuanVideo model release. The licence file is the Tencent Hunyuan Community License, a custom community licence with territorial limits. This snapshot last saw a push on 2026-04-10. ![Stars](https://img.shields.io/github/stars/Tencent-Hunyuan/HunyuanVideo-1.5?style=flat-square&label=%E2%AD%90)
- [HunyuanVideo-I2V](https://github.com/Tencent-Hunyuan/HunyuanVideo-I2V) - Image-to-video model based on HunyuanVideo. The licence file is the Tencent Hunyuan Community License, a custom community licence with territorial limits. This snapshot last saw a push on 2026-04-07. ![Stars](https://img.shields.io/github/stars/Tencent-Hunyuan/HunyuanVideo-I2V?style=flat-square&label=%E2%AD%90)
- [Latte](https://github.com/Vchitect/Latte) - Latent diffusion transformer for video generation. ![Stars](https://img.shields.io/github/stars/Vchitect/Latte?style=flat-square&label=%E2%AD%90)
- [LTX-2](https://github.com/Lightricks/LTX-2) - Open video generation model in the LTX family, from Lightricks. The repository licence file is Apache 2.0; check the licence of any model weights you download. ![Stars](https://img.shields.io/github/stars/Lightricks/LTX-2?style=flat-square&label=%E2%AD%90)
- [LTX-Video](https://github.com/Lightricks/LTX-Video) - Open video generation model and inference code from Lightricks. The repository licence file is Apache 2.0; check the licence of any model weights you download. ![Stars](https://img.shields.io/github/stars/Lightricks/LTX-Video?style=flat-square&label=%E2%AD%90)
- [Mochi](https://github.com/genmoai/mochi) - Open video generation model from Genmo. The repository licence file is Apache 2.0; check the licence of any model weights you download. ![Stars](https://img.shields.io/github/stars/genmoai/mochi?style=flat-square&label=%E2%AD%90)
- [Open-Sora](https://github.com/hpcaitech/Open-Sora) - Open-source project for reproducing a Sora-like video generation model, including training and inference code. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-04-09. ![Stars](https://img.shields.io/github/stars/hpcaitech/Open-Sora?style=flat-square&label=%E2%AD%90)
- [Open-Sora Plan](https://github.com/PKU-YuanGroup/Open-Sora-Plan) - Open video generation project that aims to build a complete text-to-video training and inference plan. This snapshot last saw a push on 2026-03-08. ![Stars](https://img.shields.io/github/stars/PKU-YuanGroup/Open-Sora-Plan?style=flat-square&label=%E2%AD%90)
- [Pyramid Flow](https://github.com/jy0205/Pyramid-Flow) - Pyramidal flow-matching method for efficient video generation. This snapshot last saw a push on 2024-12-21. Stale: last push 2024-12-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/jy0205/Pyramid-Flow?style=flat-square&label=%E2%AD%90)
- [SkyReels V2](https://github.com/SkyworkAI/SkyReels-V2) - Open video generation model from Skywork. The licence file is a custom terms document rather than a standard OSI licence. This snapshot last saw a push on 2026-01-29. ![Stars](https://img.shields.io/github/stars/SkyworkAI/SkyReels-V2?style=flat-square&label=%E2%AD%90)
- [Wan 2.1](https://github.com/Wan-Video/Wan2.1) - Open video generation model in the Wan family. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2026-03-05. ![Stars](https://img.shields.io/github/stars/Wan-Video/Wan2.1?style=flat-square&label=%E2%AD%90)
- [Wan 2.2](https://github.com/Wan-Video/Wan2.2) - Updated Wan video generation model and inference code. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2026-09-21. ![Stars](https://img.shields.io/github/stars/Wan-Video/Wan2.2?style=flat-square&label=%E2%AD%90)

## Avatar and talking head

Open portrait-animation and talking-head methods. These are not face-swap or impersonation tools. Use them only with the informed consent of the person depicted.

- [EchoMimic](https://github.com/antgroup/echomimic) - Audio-driven portrait animation method. Use only with the informed consent of the person depicted; it is listed because it is a widely used open talking-head method, not as a face-swap or impersonation tool. The repository was previously published as BadToBest/EchoMimic. This snapshot last saw a push on 2026-04-07. ![Stars](https://img.shields.io/github/stars/antgroup/echomimic?style=flat-square&label=%E2%AD%90)
- [LivePortrait](https://github.com/KlingAIResearch/LivePortrait) - Portrait animation method that transfers motion from a driving video onto a source portrait. Use only with the informed consent of the person depicted; it is listed because it is a widely used open portrait-animation method, not as a face-swap or impersonation tool. The repository was previously published as KwaiVGI/LivePortrait. The licence file is MIT. ![Stars](https://img.shields.io/github/stars/KlingAIResearch/LivePortrait?style=flat-square&label=%E2%AD%90)
- [MuseTalk](https://github.com/TMElyralab/MuseTalk) - Real-time lip-synchronization method that edits the mouth region of a talking-head video. Use only with the informed consent of the person depicted; it is listed because it is a widely used open lip-sync method, not as a face-swap or impersonation tool. The licence file is MIT. This snapshot last saw a push on 2025-09-26. ![Stars](https://img.shields.io/github/stars/TMElyralab/MuseTalk?style=flat-square&label=%E2%AD%90)
- [SadTalker](https://github.com/OpenTalker/SadTalker) - Talking-head generation method that animates a face from audio. Use only with the informed consent of the person depicted; it is listed because it is a widely used open talking-head method, not as a face-swap or impersonation tool. The licence file is Apache 2.0, except for listed third-party components. This snapshot last saw a push on 2023-10-10. Stale: last push 2024-06-26, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/OpenTalker/SadTalker?style=flat-square&label=%E2%AD%90)

## Frontends and workflows

Local frontends and ComfyUI node packs for running video generation models. ComfyUI itself is listed in Awesome Craft ImageGen and Awesome Craft Agents.

- [ComfyUI-AnimateDiff-Evolved](https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved) - ComfyUI nodes for running AnimateDiff motion modules in local video workflows. This snapshot last saw a push on 2026-07-28. ![Stars](https://img.shields.io/github/stars/Kosinkadink/ComfyUI-AnimateDiff-Evolved?style=flat-square&label=%E2%AD%90)
- [ComfyUI-CogVideoXWrapper](https://github.com/kijai/ComfyUI-CogVideoXWrapper) - ComfyUI nodes for running CogVideoX video models. This snapshot last saw a push on 2025-08-07. Stale: last push 2025-08-07, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/kijai/ComfyUI-CogVideoXWrapper?style=flat-square&label=%E2%AD%90)
- [ComfyUI-HunyuanVideoWrapper](https://github.com/kijai/ComfyUI-HunyuanVideoWrapper) - ComfyUI nodes for running HunyuanVideo models. GitHub reports no licence file. This snapshot last saw a push on 2025-08-20. Stale: last push 2025-08-20, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/kijai/ComfyUI-HunyuanVideoWrapper?style=flat-square&label=%E2%AD%90)
- [ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) - ComfyUI nodes for loading, combining, previewing and saving video in generation workflows. This snapshot last saw a push on 2026-09-02. ![Stars](https://img.shields.io/github/stars/Kosinkadink/ComfyUI-VideoHelperSuite?style=flat-square&label=%E2%AD%90)
- [ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper) - ComfyUI nodes for running Wan video models locally. ![Stars](https://img.shields.io/github/stars/kijai/ComfyUI-WanVideoWrapper?style=flat-square&label=%E2%AD%90)
- [Filmworkbench](https://github.com/martinsommer3-oss/Filmworkbench) - Turns a story prompt into a short film with Claude Code or Codex, rendering picture and sound locally in ComfyUI with MiniMax H3. MIT-licensed code. H3 weights use the MiniMax H3 Community License. ![Stars](https://img.shields.io/github/stars/martinsommer3-oss/Filmworkbench?style=flat-square&label=%E2%AD%90)
- [WanGP](https://github.com/deepbeepmeep/WanGP) - Local frontend and workflow tool for running Wan and related video generation models. The licence file is the WanGP Community License 2.0, a custom community licence. The repository was previously published as deepbeepmeep/Wan2GP. ![Stars](https://img.shields.io/github/stars/deepbeepmeep/WanGP?style=flat-square&label=%E2%AD%90)

## Video LoRA training

Training scripts and pipelines for fine-tuning video diffusion models, including LoRA.

- [diffusion-pipe](https://github.com/tdrussell/diffusion-pipe) - Training pipeline for video and image diffusion models, including LoRA training, licensed under GPL-3.0. ![Stars](https://img.shields.io/github/stars/tdrussell/diffusion-pipe?style=flat-square&label=%E2%AD%90)
- [finetrainers](https://github.com/huggingface/finetrainers) - Training toolkit for video and image diffusion models, including LoRA-style fine-tunes. The repository was previously published as a-r-r-o-w/finetrainers. This snapshot last saw a push on 2026-09-23. ![Stars](https://img.shields.io/github/stars/huggingface/finetrainers?style=flat-square&label=%E2%AD%90)
- [musubi-tuner](https://github.com/kohya-ss/musubi-tuner) - Training scripts for Wan, HunyuanVideo and related video models, including LoRA training. GitHub reports no licence file. This snapshot last saw a push on 2026-09-27. ![Stars](https://img.shields.io/github/stars/kohya-ss/musubi-tuner?style=flat-square&label=%E2%AD%90)

## Interpolation and upscaling

Frame interpolation and video super-resolution tools used after generation. Editors and FFmpeg belong in Awesome Craft Video.

- [Practical-RIFE](https://github.com/hzwer/Practical-RIFE) - Practical implementation of RIFE, a video frame interpolation method used to increase frame rate. ![Stars](https://img.shields.io/github/stars/hzwer/Practical-RIFE?style=flat-square&label=%E2%AD%90)
- [rife-ncnn-vulkan](https://github.com/nihui/rife-ncnn-vulkan) - NCNN and Vulkan port of RIFE for local video frame interpolation. This snapshot last saw a push on 2022-10-23. Stale: last push 2024-01-02, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/nihui/rife-ncnn-vulkan?style=flat-square&label=%E2%AD%90)
- [Video2X](https://github.com/k4yt3x/video2x) - Machine-learning framework for video super-resolution and frame interpolation. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2026-03-07. ![Stars](https://img.shields.io/github/stars/k4yt3x/video2x?style=flat-square&label=%E2%AD%90)

## Acceleration

Inference and distillation tools that speed up video generation. Some general attention and caching libraries are listed in Awesome Craft ImageGen.

- [Comfy-WaveSpeed](https://github.com/chengzeyi/Comfy-WaveSpeed) - ComfyUI extension for speeding up diffusion inference, including video workflows. This snapshot last saw a push on 2026-08-21. ![Stars](https://img.shields.io/github/stars/chengzeyi/Comfy-WaveSpeed?style=flat-square&label=%E2%AD%90)
- [FastVideo](https://github.com/hao-ai-lab/FastVideo) - Framework for accelerating video generation model inference and distillation. ![Stars](https://img.shields.io/github/stars/hao-ai-lab/FastVideo?style=flat-square&label=%E2%AD%90)
- [LightX2V](https://github.com/ModelTC/LightX2V) - Lightweight inference framework for video generation models. ![Stars](https://img.shields.io/github/stars/ModelTC/LightX2V?style=flat-square&label=%E2%AD%90)

## Evaluation

Benchmarks and automatic scores for comparing video generation models.

- [ChronoMagic-Bench](https://github.com/PKU-YuanGroup/ChronoMagic-Bench) - Benchmark for evaluating text-to-time-lapse video generation. This snapshot last saw a push on 2026-03-08. ![Stars](https://img.shields.io/github/stars/PKU-YuanGroup/ChronoMagic-Bench?style=flat-square&label=%E2%AD%90)
- [EvalCrafter](https://github.com/EvalCrafter/EvalCrafter) - Benchmark and evaluation suite for large video generation models. GitHub reports no licence file. This snapshot last saw a push on 2024-10-03. Stale: last push 2024-10-03, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/EvalCrafter/EvalCrafter?style=flat-square&label=%E2%AD%90)
- [VBench](https://github.com/Vchitect/VBench) - Benchmark for evaluating video generation models across multiple quality dimensions. This snapshot last saw a push on 2026-08-21. ![Stars](https://img.shields.io/github/stars/Vchitect/VBench?style=flat-square&label=%E2%AD%90)
- [VideoScore](https://github.com/TIGER-AI-Lab/VideoScore) - Automatic evaluation models for generated video quality. This snapshot last saw a push on 2025-12-04. ![Stars](https://img.shields.io/github/stars/TIGER-AI-Lab/VideoScore?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-VideoGen&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-VideoGen&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
