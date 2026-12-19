# AI Portfolio Sync — GitHub · Hugging Face · Blogs · Portfolio

**Prakash, AI Engineer — Agent Engineering & Sandbox Optimization**

One central repo that keeps everything in sync:

- **GitHub** — [github.com/prakash4946](https://github.com/prakash4946) — code for 36 ML-to-advanced-AI projects
- **Hugging Face** — [huggingface.co/prakash4946](https://huggingface.co/prakash4946) — models, datasets, and (next) live Spaces demos
- **Blogs (synced, same posts everywhere):**
  - Hashnode — [prakash4946.hashnode.dev](https://prakash4946.hashnode.dev)
  - DEV — [dev.to/prakash4946](https://dev.to/prakash4946)
  - Medium — [medium.com/@prakash4946](https://medium.com/@prakash4946)
  - Substack — [prakash4946.substack.com](https://prakash4946.substack.com)
- **Portfolio** — link to be added when provided; it will read from the same registry

## How the sync works

`scripts/sync.py` pulls the **public** GitHub repos and Hugging Face
models/datasets/Spaces through their public APIs and writes one
machine-readable registry: [`data/registry.json`](data/registry.json).
A GitHub Actions workflow re-runs it every Monday (and on demand) and
commits only when something changed. Private repos are never listed.

Current counts: see [`SYNC_STATUS.md`](SYNC_STATUS.md).

## Focus: recent AI tools, technologies & topics

| Area | Tools / topics |
|---|---|
| LLMs & reasoning | Transformers, LoRA/QLoRA fine-tuning, prompt engineering, structured outputs, small language models |
| RAG & search | Embeddings, vector databases, rerankers, semantic search, RAG evaluation |
| AI agents | Multi-agent systems, tool use, MCP, LangGraph, agent evaluation |
| Computer vision & multimodal | YOLO, U-Net, vision-language models, document AI, edge AI |
| Generative media & speech | GANs/diffusion, autoencoders, speech emotion recognition, summarization |
| Production AI / MLOps | Model serving, feature stores, drift monitoring, CI/CD for ML, Docker, vLLM/Ollama |
| Classic ML foundations | Classification, forecasting, anomaly detection, recommenders, A/B testing |

Machine-readable version: [`data/topics.json`](data/topics.json).

## Project map

Each Hugging Face model/dataset in the registry carries a
`github_project` field linking it back to its code repo, so the
portfolio site can render code + model + dataset + demo as one card
per project.

## Run it yourself

```bash
python3 scripts/sync.py   # stdlib only, no tokens needed
```
