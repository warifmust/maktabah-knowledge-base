# AGENTS.md

Instructions for AI coding agents working with **Maktabah Knowledge Base** (importing a knowledge base for a user, or maintainer publishing workflows).

## Repository Overview

- This repo is a lightweight catalog of plug-and-play Islamic RAG knowledge bases (Hadith, Dua, Fiqh, Tafsir).
- **Never commit large vector artifacts** (`*.jsonl.gz`, `*.snapshot`, `*.parquet`, `exports/`) to `git`. All heavy artifacts are hosted in GitHub Releases.
- Start by reading `catalog.json` to discover all available KBs, their release URLs, SHA-256 checksums, and embedding specs.

## Workflow 1: Importing a Knowledge Base for a User

1. Read `catalog.json` (or `kbs/<category>/<kb-id>/manifest.json`) to get the `artifacts.jsonl_gz.url` (or `artifacts.qdrant_snapshot.url`) and the `embedding` block.
2. Check the user's target vector DB and use the matching script under `scripts/`:
   - **Qdrant (fastest):** 1-command snapshot restore via `PUT http://<host>:<port>/collections/agenta_kb_<kb-id>/snapshots/recover` with `{"location": "<qdrant_snapshot.url>"}`.
   - **Qdrant (from `.jsonl.gz`, zero pip deps):** `python3 scripts/import_qdrant.py <jsonl_gz_url> --url http://<host>:<port>`
   - **Postgres / `pgvector` (and Agenta):** `python3 scripts/import_pgvector.py <jsonl_gz_url> --database-url "postgres://<username>:<password>@<host>:<port>/<database>"` (or `--docker-container <container> --user <username> --db <database>`).
   - **ChromaDB:** `python3 scripts/import_chroma.py <jsonl_gz_url> --path ./chroma_db` (or `--host <host> --port <port>`).
   - **`sqlite-vec`:** `python3 scripts/import_sqlite_vec.py <jsonl_gz_url> --db ./maktabah.db`
   - **Other vector DBs:** Stream `<jsonl_gz>` directly (line 1 is the manifest JSON; lines 2+ are `{id, source, chunk_index, text, metadata, embedding}`).
3. **Critical embedding rule:** Always remind or configure the user's RAG query pipeline to use the **exact same embedding model and dimension** listed in `manifest.json` (e.g., `openai/text-embedding-3-large` at `dimensions: 1024`, `cosine`). If the user wants a different embedder, re-embed the clean `text` + `metadata` from `.jsonl.gz`.

## Workflow 2: Adding or Updating a Knowledge Base (Maintainer Only)

1. **Islamic text integrity (strict):**
   - Always verify Arabic UTF-8 encoding and harakat before embedding.
   - Prefer verified digital Arabic + English JSON/Markdown over OCR for major Hadith collections (especially 2-column scanned PDFs).
   - For single-column PDFs with broken font layers, use vision OCR (`agenta knowledge add --ocr ...`) and inspect page 1 before running the full book.
   - Test retrieval and anti-hallucination grounding with an agent before publishing.
2. **Naming & layout:**
   - Place metadata at `kbs/<category>/<kb-id>/manifest.json` and `kbs/<category>/<kb-id>/README.md`.
   - Categories: `dua`, `hadith`, `fiqh`, `tafsir`, `aqidah`, `seerah`, `quran`, `other`.
   - Large multi-book collections (e.g., Sahih al-Bukhari) should be split per book (`sahih-bukhari-01-revelation`, `sahih-bukhari-02-belief`, ...).
3. **Packaging & release:**
   - Export to `exports/<kb-id>-v<version>.jsonl.gz` (using `scripts/export_pgvector.py`) and generate a Qdrant `.snapshot` (`scripts/import_qdrant.py --snapshot`).
   - Record exact `size_bytes` and `sha256` in both `kbs/<category>/<kb-id>/manifest.json` and `catalog.json`.
   - Validate JSON files against `schemas/manifest.schema.json` and update the table in `README.md`.
   - Publish artifacts via `gh release create <kb-id>-v<version> exports/<kb-id>-v<version>.jsonl.gz exports/<kb-id>-v<version>.snapshot`.

## Documentation Conventions

- Never hardcode real IPs, hostnames, usernames, or passwords in docs; use `<host>`, `<port>`, `<username>`, `<password>`, `<database>`, `<container>`.
- Avoid em dashes in Markdown files.
- Keep scripts minimal, self-contained, and executable (`chmod +x scripts/*.py`).
