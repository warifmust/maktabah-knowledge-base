# Maktabah Knowledge Base

Open-source, plug-and-play Islamic RAG knowledge bases (**Hadith, Dua, Fiqh, Tafsir**) with pre-computed vector embeddings ready to import into **pgvector**, **Qdrant**, **Agenta**, or any vector database — with **zero re-embedding**.

## Available Knowledge Bases

| ID | Title | Category | Languages | Chunks | Embedder | Vectors | Release |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `hisnul-muslim` | [Hisnul Muslim (Fortress of the Muslim)](kbs/dua/hisnul-muslim/README.md) | Dua | Arabic, English | 223 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`hisnul-muslim-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/hisnul-muslim-v1.0.0) |

See [`catalog.json`](catalog.json) for the machine-readable registry of all KBs.

---

## Important: Query-Time Embedding Model

Pre-computed vectors are bound to the **exact embedding model and dimension** listed in each KB's `manifest.json`.
- To search a KB without re-embedding, query it with the **same embedding model** (e.g., `openai/text-embedding-3-large` at `dimensions: 1024`).
- If you prefer a different embedding model (e.g., local `BAAI/bge-m3`), you can still use the clean, pre-chunked UTF-8 Arabic + English text inside the `.jsonl.gz` bundle and re-embed it with your own model.

---

## Quickstart: Plug-and-Play Import

### Option 1 — Qdrant (1-Command Snapshot Restore)
Restore directly from the GitHub Release snapshot URL:
```bash
curl -X PUT "http://localhost:6333/collections/agenta_kb_hisnul-muslim/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.snapshot"}'
```

Or import the universal `.jsonl.gz` bundle into Qdrant (also registers it for [Agenta](https://github.com/warifmust/agenta)):
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --url http://127.0.0.1:6333
```

### Option 2 — Postgres / `pgvector` (and Agenta)
Import the universal `.jsonl.gz` bundle into Postgres (`pgvector`):
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --database-url "postgres://agenta:password@127.0.0.1:5432/agenta"
```
*(Or pass `--docker-container pgvector --user agenta --db agenta` to import via `docker exec` with zero Python DB drivers.)*

---

## Repository Structure

```text
maktabah-knowledge-base/
├── catalog.json                  # Master catalog of all KBs
├── schemas/
│   └── manifest.schema.json      # Manifest JSON Schema
├── scripts/
│   ├── import_qdrant.py          # Universal .jsonl.gz -> Qdrant importer
│   ├── import_pgvector.py        # Universal .jsonl.gz -> pgvector / Agenta importer
│   └── export_pgvector.py        # Export pgvector KB -> portable .jsonl.gz
└── kbs/
    ├── dua/
    │   └── hisnul-muslim/
    │       ├── manifest.json
    │       └── README.md
    ├── hadith/
    ├── fiqh/
    └── tafsir/
```

Heavy vector artifacts (`.jsonl.gz`, `.snapshot`, `.parquet`) are hosted in **GitHub Releases** so cloning this repo always stays fast and lightweight.

---

## Contributing

To contribute a new Islamic knowledge base:
1. Add `kbs/<category>/<kb-id>/manifest.json` (following `schemas/manifest.schema.json`) and `README.md`.
2. Verify Arabic text & harakat integrity before embedding.
3. Add an entry to `catalog.json` and attach the `.jsonl.gz` (and optional `.snapshot`) to a release.

## License

Scripts and schemas in this repository are MIT-licensed (see [`LICENSE`](LICENSE)). Individual knowledge bases note their source editions and attribution in their respective `manifest.json` and `README.md`.
