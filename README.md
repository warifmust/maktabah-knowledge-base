# Maktabah Knowledge Base

Open-source, plug-and-play Islamic RAG knowledge bases (**Hadith, Dua, Fiqh, Tafsir**) with pre-computed vector embeddings ready to import into **Qdrant**, **Postgres (`pgvector`)**, **ChromaDB**, **`sqlite-vec`**, **Agenta**, or any vector database — with **zero re-embedding**.

## Available Knowledge Bases

| ID | Title | Category | Languages | Chunks | Embedder | Vectors | Release |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `hisnul-muslim` | [Hisnul Muslim (Fortress of the Muslim)](kbs/dua/hisnul-muslim/README.md) | Dua | Arabic, English | 223 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`hisnul-muslim-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/hisnul-muslim-v1.0.0) |
| `nawawi-40` | [An-Nawawi's 40 Hadith (with Commentary)](kbs/hadith/nawawi-40/README.md) | Hadith | Arabic, English | 182 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`nawawi-40-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/nawawi-40-v1.0.0) |

See [`catalog.json`](catalog.json) for the machine-readable registry of all KBs.

---

## Important: Query-Time Embedding Model

Pre-computed vectors are bound to the **exact embedding model and dimension** listed in each KB's `manifest.json`.
- To search a KB **without re-embedding**, embed user queries with the **same model and dimension** (e.g., `openai/text-embedding-3-large` with `dimensions: 1024`).
- Want to use a different model (e.g. local `BAAI/bge-m3`)? Every `.jsonl.gz` bundle also contains the clean, pre-chunked UTF-8 Arabic + English text and metadata, so you can re-embed it directly with your preferred model.

---

## How to Import (Plug-and-Play)

All importer scripts accept either a **local `.jsonl.gz` file** or a **direct GitHub Release HTTPS URL**.

### 1. Qdrant
**Fastest (1-command `.snapshot` restore, zero Python needed):**
```bash
curl -X PUT "http://localhost:6333/collections/agenta_kb_hisnul-muslim/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.snapshot"}'
```

**Or from the universal `.jsonl.gz` bundle** (zero pip dependencies):
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --url http://127.0.0.1:6333
```

---

### 2. Postgres / `pgvector` (and Agenta)
**With local `psql`:**
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --database-url "postgres://agenta:password@127.0.0.1:5432/agenta"
```

**Or directly into a `pgvector` Docker container (no local `psql` needed):**
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --docker-container pgvector --user agenta --db agenta
```

---

### 3. ChromaDB
```bash
pip install chromadb

# Local persistent folder:
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --path ./chroma_db

# Or remote Chroma server:
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --host 127.0.0.1 --port 8000
```

---

### 4. `sqlite-vec` (Zero-Server Local SQLite)
```bash
pip install sqlite-vec

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```

---

### 5. Any Other Vector DB (Milvus, Weaviate, Pinecone, LanceDB, FAISS, DuckDB)
Every `.jsonl.gz` bundle has a simple, standard format:
- **Line 1:** manifest JSON (`{"_type": "manifest", "name", "embedder", "dimension", "distance", "chunk_count"}`)
- **Lines 2+:** one chunk per line (`{"id", "source", "chunk_index", "text", "metadata", "embedding"}`)

```python
import gzip, json

with gzip.open("hisnul-muslim-v1.0.0.jsonl.gz", "rt", encoding="utf-8") as f:
    manifest = json.loads(f.readline())
    for line in f:
        chunk = json.loads(line)
        # chunk["id"], chunk["text"], chunk["metadata"], chunk["embedding"] (list[float])
```

---

## How to Export & Publish a New KB

1. **Export from `pgvector`:**
   ```bash
   python3 scripts/export_pgvector.py <kb-name> -o exports/<kb-name>-v1.0.0.jsonl.gz
   ```
2. **(Optional) Generate a Qdrant `.snapshot`:**
   ```bash
   python3 scripts/import_qdrant.py exports/<kb-name>-v1.0.0.jsonl.gz --url http://127.0.0.1:6333 --snapshot
   ```
3. **Add metadata to git:**
   - Create `kbs/<category>/<kb-id>/manifest.json` (following [`schemas/manifest.schema.json`](schemas/manifest.schema.json)) and `README.md`.
   - Add the entry to [`catalog.json`](catalog.json).
4. **Upload the heavy `.jsonl.gz` and `.snapshot` files to a GitHub Release** (never commit them directly to `git`):
   ```bash
   gh release create <kb-id>-v1.0.0 exports/<kb-id>-v1.0.0.jsonl.gz exports/<kb-id>-v1.0.0.snapshot
   ```

---

## Repository Structure

```text
maktabah-knowledge-base/
├── catalog.json                  # Master catalog of all KBs
├── schemas/
│   └── manifest.schema.json      # Manifest JSON Schema
├── scripts/
│   ├── import_qdrant.py          # .jsonl.gz -> Qdrant (zero deps)
│   ├── import_pgvector.py        # .jsonl.gz -> Postgres/pgvector & Agenta
│   ├── import_chroma.py          # .jsonl.gz -> ChromaDB
│   ├── import_sqlite_vec.py      # .jsonl.gz -> SQLite (sqlite-vec)
│   └── export_pgvector.py        # pgvector -> portable .jsonl.gz
└── kbs/
    ├── dua/
    │   └── hisnul-muslim/
    │       ├── manifest.json
    │       └── README.md
    ├── hadith/
    ├── fiqh/
    └── tafsir/
```

## License

Scripts and schemas in this repository are MIT-licensed (see [`LICENSE`](LICENSE)). Individual knowledge bases note their source editions and attribution in their respective `manifest.json` and `README.md`.
