#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-17"
ACTIVE_SINCE = "2026-10-18"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft VideoGen"
SLUG = "Awesome-Craft-VideoGen"
TAGLINE = "A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation."
SVG = "craft-videogen.svg"
SVG_ALT = "Pixel-art workshop with a film-strip of frames, a timeline and a playback board on a workbench, labelled CRAFT VIDEOGEN"
LEAD = (
    "Open-source tools can now cover a large part of a local video-generation workflow: "
    "open text-to-video and image-to-video models, portrait-animation methods, ComfyUI video "
    "node packs and frontends, video LoRA trainers, frame interpolation and upscaling, "
    "acceleration libraries, and evaluation benchmarks. Still-image models and UIs, including "
    "ComfyUI itself, are listed in Awesome Craft ImageGen; some of those UIs also appear in "
    "Awesome Craft Agents. Video editors, FFmpeg, Remotion, subtitles and screen recording are "
    "listed in Awesome Craft Video. Traditional video editors are listed in Awesome Craft Creative. "
    "This list does not include NSFW-focused tools, or deepfake and face-swap tools built for "
    "impersonation. The portrait-animation tools below are listed because they are widely used "
    "open methods for animating a face from a driving video or from speech, not as face-swap "
    "tools, and they require the informed consent of the person depicted. Every GitHub entry "
    "below was checked on 2026-11-17. Check each project's code licence and, separately, the "
    "licence of any model weights you download. Some model weights use a custom community "
    "licence with territorial limits; those cases are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it, and read the licence of any model weights "
    "separately from the code. Some weights use a custom community licence with territorial "
    "limits, or another non-OSI licence. Repositories with no licence file are also flagged "
    "in the entry text."
)

C = [
    (
        "Open text-to-video and image-to-video models",
        None,
        [
            (
                "Allegro",
                "rhymes-ai/Allegro",
                "Open video generation model. The repository licence file is Apache 2.0. This snapshot last saw a push on 2025-02-07.",
            ),
            (
                "AnimateDiff",
                "guoyww/AnimateDiff",
                "Method for turning an existing text-to-image diffusion model into a short video generator by adding a motion adapter. This snapshot last saw a push on 2024-07-17.",
            ),
            (
                "CogVideo",
                "zai-org/CogVideo",
                "Open video generation models including CogVideoX. The repository licence file is Apache 2.0; check the licence of any model weights you download. The repository was previously published as THUDM/CogVideo. This snapshot last saw a push on 2025-11-04.",
            ),
            (
                "EasyAnimate",
                "aigc-apps/EasyAnimate",
                "End-to-end toolkit for high-resolution and long video generation based on transformer diffusion. This snapshot last saw a push on 2025-03-06.",
            ),
            (
                "FramePack",
                "lllyasviel/FramePack",
                "Official implementation and desktop software for next-frame-prediction video diffusion, aimed at generating longer videos by packing frame context. This snapshot last saw a push on 2025-10-16.",
            ),
            (
                "HunyuanVideo",
                "Tencent-Hunyuan/HunyuanVideo",
                "Open text-to-video model from Tencent Hunyuan. The licence file is the Tencent Hunyuan Community License, a custom community licence that the file says does not apply in the European Union, the United Kingdom and South Korea.",
            ),
            (
                "HunyuanVideo 1.5",
                "Tencent-Hunyuan/HunyuanVideo-1.5",
                "Updated HunyuanVideo model release. The licence file is the Tencent Hunyuan Community License, a custom community licence with territorial limits. This snapshot last saw a push on 2026-04-10.",
            ),
            (
                "HunyuanVideo-I2V",
                "Tencent-Hunyuan/HunyuanVideo-I2V",
                "Image-to-video model based on HunyuanVideo. The licence file is the Tencent Hunyuan Community License, a custom community licence with territorial limits. This snapshot last saw a push on 2026-04-07.",
            ),
            (
                "Latte",
                "Vchitect/Latte",
                "Latent diffusion transformer for video generation.",
            ),
            (
                "LTX-2",
                "Lightricks/LTX-2",
                "Open video generation model in the LTX family, from Lightricks. The repository licence file is Apache 2.0; check the licence of any model weights you download.",
            ),
            (
                "LTX-Video",
                "Lightricks/LTX-Video",
                "Open video generation model and inference code from Lightricks. The repository licence file is Apache 2.0; check the licence of any model weights you download.",
            ),
            (
                "Mochi",
                "genmoai/mochi",
                "Open video generation model from Genmo. The repository licence file is Apache 2.0; check the licence of any model weights you download.",
            ),
            (
                "Open-Sora",
                "hpcaitech/Open-Sora",
                "Open-source project for reproducing a Sora-like video generation model, including training and inference code. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-04-09.",
            ),
            (
                "Open-Sora Plan",
                "PKU-YuanGroup/Open-Sora-Plan",
                "Open video generation project that aims to build a complete text-to-video training and inference plan. This snapshot last saw a push on 2026-03-08.",
            ),
            (
                "Pyramid Flow",
                "jy0205/Pyramid-Flow",
                "Pyramidal flow-matching method for efficient video generation. This snapshot last saw a push on 2024-12-21.",
            ),
            (
                "SkyReels V2",
                "SkyworkAI/SkyReels-V2",
                "Open video generation model from Skywork. The licence file is a custom terms document rather than a standard OSI licence. This snapshot last saw a push on 2026-01-29.",
            ),
            (
                "Wan 2.1",
                "Wan-Video/Wan2.1",
                "Open video generation model in the Wan family. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2026-03-05.",
            ),
            (
                "Wan 2.2",
                "Wan-Video/Wan2.2",
                "Updated Wan video generation model and inference code. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2026-09-21.",
            ),
        ],
    ),
    (
        "Avatar and talking head",
        None,
        [
            (
                "EchoMimic",
                "antgroup/echomimic",
                "Audio-driven portrait animation method. Use only with the informed consent of the person depicted; it is listed because it is a widely used open talking-head method, not as a face-swap or impersonation tool. The repository was previously published as BadToBest/EchoMimic. This snapshot last saw a push on 2026-04-07.",
            ),
            (
                "LivePortrait",
                "KlingAIResearch/LivePortrait",
                "Portrait animation method that transfers motion from a driving video onto a source portrait. Use only with the informed consent of the person depicted; it is listed because it is a widely used open portrait-animation method, not as a face-swap or impersonation tool. The repository was previously published as KwaiVGI/LivePortrait. The licence file is MIT.",
            ),
            (
                "MuseTalk",
                "TMElyralab/MuseTalk",
                "Real-time lip-synchronization method that edits the mouth region of a talking-head video. Use only with the informed consent of the person depicted; it is listed because it is a widely used open lip-sync method, not as a face-swap or impersonation tool. The licence file is MIT. This snapshot last saw a push on 2025-09-26.",
            ),
            (
                "SadTalker",
                "OpenTalker/SadTalker",
                "Talking-head generation method that animates a face from audio. Use only with the informed consent of the person depicted; it is listed because it is a widely used open talking-head method, not as a face-swap or impersonation tool. The licence file is Apache 2.0, except for listed third-party components. This snapshot last saw a push on 2023-10-10.",
            ),
        ],
    ),
    (
        "Frontends and workflows",
        None,
        [
            (
                "ComfyUI-AnimateDiff-Evolved",
                "Kosinkadink/ComfyUI-AnimateDiff-Evolved",
                "ComfyUI nodes for running AnimateDiff motion modules in local video workflows. This snapshot last saw a push on 2026-07-28.",
            ),
            (
                "ComfyUI-CogVideoXWrapper",
                "kijai/ComfyUI-CogVideoXWrapper",
                "ComfyUI nodes for running CogVideoX video models. This snapshot last saw a push on 2025-08-07.",
            ),
            (
                "ComfyUI-HunyuanVideoWrapper",
                "kijai/ComfyUI-HunyuanVideoWrapper",
                "ComfyUI nodes for running HunyuanVideo models. GitHub reports no licence file. This snapshot last saw a push on 2025-08-20.",
            ),
            (
                "ComfyUI-VideoHelperSuite",
                "Kosinkadink/ComfyUI-VideoHelperSuite",
                "ComfyUI nodes for loading, combining, previewing and saving video in generation workflows. This snapshot last saw a push on 2026-09-02.",
            ),
            (
                "ComfyUI-WanVideoWrapper",
                "kijai/ComfyUI-WanVideoWrapper",
                "ComfyUI nodes for running Wan video models locally.",
            ),
            (
                "WanGP",
                "deepbeepmeep/WanGP",
                "Local frontend and workflow tool for running Wan and related video generation models. The licence file is the WanGP Community License 2.0, a custom community licence. The repository was previously published as deepbeepmeep/Wan2GP.",
            ),
        ],
    ),
    (
        "Video LoRA training",
        None,
        [
            (
                "diffusion-pipe",
                "tdrussell/diffusion-pipe",
                "Training pipeline for video and image diffusion models, including LoRA training, licensed under GPL-3.0.",
            ),
            (
                "finetrainers",
                "huggingface/finetrainers",
                "Training toolkit for video and image diffusion models, including LoRA-style fine-tunes. The repository was previously published as a-r-r-o-w/finetrainers. This snapshot last saw a push on 2026-09-23.",
            ),
            (
                "musubi-tuner",
                "kohya-ss/musubi-tuner",
                "Training scripts for Wan, HunyuanVideo and related video models, including LoRA training. GitHub reports no licence file. This snapshot last saw a push on 2026-09-27.",
            ),
        ],
    ),
    (
        "Interpolation and upscaling",
        None,
        [
            (
                "Practical-RIFE",
                "hzwer/Practical-RIFE",
                "Practical implementation of RIFE, a video frame interpolation method used to increase frame rate.",
            ),
            (
                "rife-ncnn-vulkan",
                "nihui/rife-ncnn-vulkan",
                "NCNN and Vulkan port of RIFE for local video frame interpolation. This snapshot last saw a push on 2022-10-23.",
            ),
            (
                "Video2X",
                "k4yt3x/video2x",
                "Machine-learning framework for video super-resolution and frame interpolation. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2026-03-07.",
            ),
        ],
    ),
    (
        "Acceleration",
        None,
        [
            (
                "Comfy-WaveSpeed",
                "chengzeyi/Comfy-WaveSpeed",
                "ComfyUI extension for speeding up diffusion inference, including video workflows. This snapshot last saw a push on 2026-08-21.",
            ),
            (
                "FastVideo",
                "hao-ai-lab/FastVideo",
                "Framework for accelerating video generation model inference and distillation.",
            ),
            (
                "LightX2V",
                "ModelTC/LightX2V",
                "Lightweight inference framework for video generation models.",
            ),
        ],
    ),
    (
        "Evaluation",
        None,
        [
            (
                "ChronoMagic-Bench",
                "PKU-YuanGroup/ChronoMagic-Bench",
                "Benchmark for evaluating text-to-time-lapse video generation. This snapshot last saw a push on 2026-03-08.",
            ),
            (
                "EvalCrafter",
                "EvalCrafter/EvalCrafter",
                "Benchmark and evaluation suite for large video generation models. GitHub reports no licence file. This snapshot last saw a push on 2024-10-03.",
            ),
            (
                "VBench",
                "Vchitect/VBench",
                "Benchmark for evaluating video generation models across multiple quality dimensions. This snapshot last saw a push on 2026-08-21.",
            ),
            (
                "VideoScore",
                "TIGER-AI-Lab/VideoScore",
                "Automatic evaluation models for generated video quality. This snapshot last saw a push on 2025-12-04.",
            ),
        ],
    ),
]

INTRO = {
    "Open text-to-video and image-to-video models": "Public model repositories and official inference code for text-to-video and image-to-video generation. Code licences and weight licences are often different; custom community licences are flagged in the entry text.\n",
    "Avatar and talking head": "Open portrait-animation and talking-head methods. These are not face-swap or impersonation tools. Use them only with the informed consent of the person depicted.\n",
    "Frontends and workflows": "Local frontends and ComfyUI node packs for running video generation models. ComfyUI itself is listed in Awesome Craft ImageGen and Awesome Craft Agents.\n",
    "Video LoRA training": "Training scripts and pipelines for fine-tuning video diffusion models, including LoRA.\n",
    "Interpolation and upscaling": "Frame interpolation and video super-resolution tools used after generation. Editors and FFmpeg belong in Awesome Craft Video.\n",
    "Acceleration": "Inference and distillation tools that speed up video generation. Some general attention and caching libraries are listed in Awesome Craft ImageGen.\n",
    "Evaluation": "Benchmarks and automatic scores for comparing video generation models.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
