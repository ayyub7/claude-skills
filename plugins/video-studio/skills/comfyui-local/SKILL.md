---
name: comfyui-local
description: "Use for free local image and video generation with ComfyUI on your own GPU (tested on a 12 GB GPU). Prefers a ComfyUI MCP connector, with memory-safe defaults."
---

# ComfyUI on your own PC (free, local GPU)

No credits, no cloud: images, short video, upscaling and background removal on your own GPU.

## Connect (cheapest first)
1. **ComfyUI MCP connector** (for example `comfyui-mcp` run with npx and added to the agent's MCP config). It talks to ComfyUI's local API at `http://127.0.0.1:8188`.
   - ComfyUI / Comfy Desktop must be running.
   - Start with a health check (GPU, free VRAM, installed models, recent errors).
   - Generate (image / video / upscale / remove background), wait for completion, list outputs and save them to a project folder.
   - Models: list local models; check the download status **before** starting a download (never duplicate a download ComfyUI is already doing). Download only from official sources (e.g. Comfy-Org on Hugging Face). Ask before downloads over ~20 GB total.
2. **Fallback**: drive the Comfy Desktop window with computer use. It works but costs far more tokens per image — say so and prefer fixing the connector.

## Settings that work on a 12 GB GPU
- A turbo image model at ~8 steps, CFG ~1.0, is fast and good (for example Z-Image Turbo with its text encoder and VAE). If you run out of memory, use an fp8 variant or set the weight dtype to fp8.
- Close heavy apps before loading big models; system RAM matters too.
- 9:16 sizes for Reels: 768×1344 or 720×1280. Upscale afterwards instead of generating huge.
- Run one heavy GPU job at a time. If other programs (Blender, another ComfyUI queue) share the GPU, wait for the queue to empty first.

## Rules
- Never install unknown custom nodes or run code from untrusted repositories.
- No brand logos or real people's likeness unless the user provides them and has the right to use them.
- Report where every output file was saved.
