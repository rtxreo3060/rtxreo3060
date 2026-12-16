<div align="center">
  <a href="https://github.com/rtxreo3060/Simplex-135M">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero.svg" />
      <img src="./assets/hero.svg" width="100%" alt="Deeptak Shaw (reeeo.exe) — Systems & Applied AI Engineer" />
    </picture>
  </a>
</div>

<p align="center">
  <a href="https://prithibi-archive.vercel.app"><strong>prithibi-archive.vercel.app</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="https://linkedin.com/in/deeptak-shaw-b124bb303">LinkedIn</a>
  &nbsp;&middot;&nbsp;
  <a href="https://x.com/DeeptakS">X / @DeeptakS</a>
  &nbsp;&middot;&nbsp;
  <a href="https://instagram.com/reeeo.exe">Instagram</a>
  &nbsp;&middot;&nbsp;
  <a href="mailto:shaw.rio2005@gmail.com">Email</a>
</p>

---

### Selected Work

<div align="center">
  <a href="https://github.com/rtxreo3060/Simplex-135M">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-simplex-light.svg" />
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-simplex.svg" />
      <img src="./assets/project-simplex.svg" width="49%" alt="Simplex-135M" />
    </picture>
  </a>
  <a href="https://prithibi-archive.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-prithibi-light.svg" />
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-prithibi.svg" />
      <img src="./assets/project-prithibi.svg" width="49%" alt="Prithibi Archive" />
    </picture>
  </a>
</div>

<br />

| Repository / Project | Domain | Engineering Highlights | Stack |
| :--- | :--- | :--- | :--- |
| **[`Simplex-135M`](https://github.com/rtxreo3060/Simplex-135M)** | Small Language Models | From-scratch decoder-only Transformer (`Pre-RMSNorm`, `RoPE`, `GQA 9:3`, `SwiGLU`, weight-tied embeddings, chunked CE) with single-GPU `bfloat16` KV-cached CUDA inference, scaling from `135.2M` through `760M` to `857.5M`. | `PyTorch` · `CUDA` · `tiktoken` · `HF Datasets` |
| **[`Prithibi Archive`](https://prithibi-archive.vercel.app)** | Web Platform & 3D | Official band web platform pairing a custom WebGL/GLSL 3D Earth renderer with a structured editorial CMS backend and edge delivery. | `Next.js` · `TypeScript` · `WebGL/GLSL` · `Sanity` · `Vercel` |
| **[`WeatherReportSystem`](https://github.com/rtxreo3060/WeatherReportSystem)** | Systems & OOP | Modular Java engine integrating live Open-Meteo REST telemetry via `HttpClient`, physical-bounds validation, and crash-safe atomic JSON persistence (`ATOMIC_MOVE`) with corruption guards. | `Java` · `Gson` · `HttpClient` · `OOP` |

---

### Architecture Spotlight — Simplex-135M

<div align="center">
  <a href="https://github.com/rtxreo3060/Simplex-135M/blob/main/slm/transformer.py">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./assets/simplex-spec-light.svg" />
      <source media="(prefers-color-scheme: dark)" srcset="./assets/simplex-spec.svg" />
      <img src="./assets/simplex-spec.svg" width="100%" alt="Simplex-135M Transformer Architecture & Scaling Spec" />
    </picture>
  </a>
</div>

<p align="center">
  <sub>Inspect the implementation in <a href="https://github.com/rtxreo3060/Simplex-135M/blob/main/slm/transformer.py"><code>slm/transformer.py</code></a> and literature notes in <a href="https://github.com/rtxreo3060/Simplex-135M/blob/main/docs/literature_review.md"><code>docs/literature_review.md</code></a>.</sub>
</p>

---

### Current Focus & Engineering Stack

- **Small Language Models on Consumer Silicon** — Pre-training and aligning custom `135M → 857M` Transformer models end-to-end (`TinyStories` → `FineWeb-Edu` → `1.06B` mixed replay → `SFT` / `DPO`) within a 12 GB VRAM budget.
- **Shader-Driven Web Engineering** — Designing minimal, fast web platforms on `Next.js`, `TypeScript`, `Sanity CMS`, and custom `WebGL / GLSL` pipelines.
- **AI-Native Development Workflows** — Orchestrating multi-agent coding, verification, and rapid systems prototyping across modern CLI and IDE agent harnesses.

| Layer | Technologies & Instruments |
| :--- | :--- |
| **AI & Neural Systems** | `PyTorch` · `CUDA (bfloat16)` · `RoPE / GQA / SwiGLU` · `SFT & DPO` · `tiktoken` · `Hugging Face Datasets` |
| **Web & Graphics** | `Next.js` · `React` · `TypeScript` · `WebGL / GLSL` · `Tailwind CSS` · `Sanity Headless CMS` · `Vercel` · `Cloudflare` |
| **Core & Systems** | `Python` · `Java` · `C` · `Swift` · `Git` · `PowerShell` · `VS Code` · `JetBrains (IntelliJ / PyCharm / WebStorm)` |
| **Agentic Tooling** | `Antigravity` · `Claude Code` · `OpenAI Codex` · `OpenCode` · `T3 Code` |
| **Local Lab** | `Intel i5-11400F` · `NVIDIA RTX 3060 12 GB` · `16 GB RAM` · `Dual 27" WQHD 200Hz` · `Truthear GATE + CX31993` |

---

### Activity & Telemetry

<!--START_SECTION:waka-->
<!--END_SECTION:waka-->

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="./profile-3d-contrib/profile-green.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="./profile-3d-contrib/profile-night-view.svg" />
    <img src="./profile-3d-contrib/profile-night-view.svg" width="100%" alt="3D Contribution Graph" />
  </picture>
</div>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rtxreo3060/rtxreo3060/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rtxreo3060/rtxreo3060/output/github-contribution-grid-snake.svg" />
    <img alt="Contribution snake animation" src="https://raw.githubusercontent.com/rtxreo3060/rtxreo3060/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</div>

---

### Guestbook

<sub>Sign the profile by opening an issue prefixed with <code>guestbook:</code> — <a href="https://github.com/rtxreo3060/rtxreo3060/issues/new?title=guestbook%3A+Hello+from+GitHub!&body=Edit+the+title+above+(keep+guestbook%3A)+and+click+Submit+new+issue+to+sign+the+guestbook.">Leave a note &rarr;</a></sub>

<br /><br />

<!-- GUESTBOOK:START -->
| Date | Visitor | Message |
| :--- | :--- | :--- |
| `2026-12-03` | [@rtxreo3060](https://github.com/rtxreo3060) | Guestbook initialized. Leave a note! |
<!-- GUESTBOOK:END -->

<br />

<sub><strong>Off-Screen:</strong> Acoustic guitar, vocals &amp; Bengali rock songwriting &middot; Candid portrait photography &amp; film color grading &middot; Sekiro / RDR2 / RE4 &middot; Early-morning highway rides</sub>
