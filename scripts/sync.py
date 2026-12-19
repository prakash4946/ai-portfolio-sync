#!/usr/bin/env python3
"""Sync public GitHub repos + Hugging Face models/datasets into one registry.

Public APIs only: private repos are never listed. Stdlib only, no tokens needed.
Run: python3 scripts/sync.py
"""
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "prakash4946"
ROOT = Path(__file__).resolve().parent.parent

# HF items whose name differs from the GitHub project they belong to.
ALIASES = {
    "text-summarization-bart": "text-summarization",
    "semantic-search-embeddings": "semantic-search-engine",
    "rag-reranker-crossencoder": "rag-document-chatbot",
    "multimodal-vision-vqa": "multimodal-ai-app",
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ai-portfolio-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    repos = fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=updated")
    models = fetch(f"https://huggingface.co/api/models?author={USER}&limit=100")
    datasets = fetch(f"https://huggingface.co/api/datasets?author={USER}&limit=100")
    spaces = fetch(f"https://huggingface.co/api/spaces?author={USER}&limit=100")

    github = [
        {
            "name": r["name"],
            "url": r["html_url"],
            "description": r.get("description"),
            "topics": r.get("topics", []),
            "language": r.get("language"),
            "updated_at": r.get("updated_at"),
        }
        for r in repos
        if not r.get("private")
    ]
    repo_names = {r["name"] for r in github}

    def hf_items(items, kind):
        out = []
        for it in items:
            short = it["id"].split("/", 1)[-1]
            linked = short if short in repo_names else ALIASES.get(short)
            out.append(
                {
                    "id": it["id"],
                    "name": short,
                    "url": f"https://huggingface.co/{'datasets/' if kind == 'dataset' else 'spaces/' if kind == 'space' else ''}{it['id']}",
                    "github_project": linked,
                    "downloads": it.get("downloads"),
                    "likes": it.get("likes"),
                    "last_modified": it.get("lastModified"),
                }
            )
        return out

    registry = {
        "user": USER,
        "synced_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "profiles": {
            "github": f"https://github.com/{USER}",
            "huggingface": f"https://huggingface.co/{USER}",
            "portfolio": None,  # filled in when the portfolio link is provided
        },
        "counts": {
            "github_public_repos": len(github),
            "huggingface_models": len(models),
            "huggingface_datasets": len(datasets),
            "huggingface_spaces": len(spaces),
        },
        "github_repos": github,
        "huggingface_models": hf_items(models, "model"),
        "huggingface_datasets": hf_items(datasets, "dataset"),
        "huggingface_spaces": hf_items(spaces, "space"),
    }

    (ROOT / "data" / "registry.json").write_text(json.dumps(registry, indent=2) + "\n")

    c = registry["counts"]
    status = f"""# Sync status

Last synced: {registry['synced_at']}

| Source | Count |
|---|---|
| GitHub public repos | {c['github_public_repos']} |
| Hugging Face models | {c['huggingface_models']} |
| Hugging Face datasets | {c['huggingface_datasets']} |
| Hugging Face Spaces | {c['huggingface_spaces']} |
| Portfolio | not linked yet |

Full machine-readable registry: [`data/registry.json`](data/registry.json)
"""
    (ROOT / "SYNC_STATUS.md").write_text(status)
    print(json.dumps(c, indent=2))


if __name__ == "__main__":
    main()
