# Maktabah Knowledge Base

Open-source, plug-and-play Islamic RAG knowledge bases (**Hadith, Dua, Fiqh, Tafsir**) with pre-computed vector embeddings ready to import into **Qdrant**, **Postgres (`pgvector`)**, **ChromaDB**, **`sqlite-vec`**, **Agenta**, or any vector database, with **zero re-embedding**.

## Available Knowledge Bases

| ID | Title | Category | Languages | Chunks | Embedder | Vectors | Release |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `hisnul-muslim` | [Hisnul Muslim (Fortress of the Muslim)](kbs/dua/hisnul-muslim/README.md) | Dua | Arabic, English | 223 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`hisnul-muslim-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/hisnul-muslim-v1.0.0) |
| `nawawi-40` | [An-Nawawi's 40 Hadith (with Commentary)](kbs/hadith/nawawi-40/README.md) | Hadith | Arabic, English | 182 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`nawawi-40-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/nawawi-40-v1.0.0) |
| `sahih-bukhari-01-revelation` | [Sahih al-Bukhari, Book 1: Revelation (1-7)](kbs/hadith/sahih-bukhari-01-revelation/README.md) | Hadith | Arabic, English | 10 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-01-revelation-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-01-revelation-v1.0.0) |
| `sahih-bukhari-02-belief` | [Sahih al-Bukhari, Book 2: Belief (8-58)](kbs/hadith/sahih-bukhari-02-belief/README.md) | Hadith | Arabic, English | 51 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-02-belief-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-02-belief-v1.0.0) |
| `sahih-bukhari-03-knowledge` | [Sahih al-Bukhari, Book 3: Knowledge (59-134)](kbs/hadith/sahih-bukhari-03-knowledge/README.md) | Hadith | Arabic, English | 77 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-03-knowledge-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-03-knowledge-v1.0.0) |
| `sahih-bukhari-04-wudu` | [Sahih al-Bukhari, Book 4: Ablutions / Wudu (135-247)](kbs/hadith/sahih-bukhari-04-wudu/README.md) | Hadith | Arabic, English | 113 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-04-wudu-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-04-wudu-v1.0.0) |
| `sahih-bukhari-05-ghusl` | [Sahih al-Bukhari, Book 5: Bathing / Ghusl (248-293)](kbs/hadith/sahih-bukhari-05-ghusl/README.md) | Hadith | Arabic, English | 46 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-05-ghusl-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-05-ghusl-v1.0.0) |
| `sahih-bukhari-06-hayd` | [Sahih al-Bukhari, Book 6: Menstrual Periods / Hayd (294-333)](kbs/hadith/sahih-bukhari-06-hayd/README.md) | Hadith | Arabic, English | 37 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-06-hayd-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-06-hayd-v1.0.0) |
| `sahih-bukhari-07-tayammum` | [Sahih al-Bukhari, Book 7: Tayammum (334-348)](kbs/hadith/sahih-bukhari-07-tayammum/README.md) | Hadith | Arabic, English | 16 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-07-tayammum-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-07-tayammum-v1.0.0) |
| `sahih-bukhari-08-salat` | [Sahih al-Bukhari, Book 8: Prayers / Salat (349-520)](kbs/hadith/sahih-bukhari-08-salat/README.md) | Hadith | Arabic, English | 168 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-08-salat-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-08-salat-v1.0.0) |
| `sahih-bukhari-09-prayer-times` | [Sahih al-Bukhari, Book 9: Times of the Prayers (522-602)](kbs/hadith/sahih-bukhari-09-prayer-times/README.md) | Hadith | Arabic, English | 77 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-09-prayer-times-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-09-prayer-times-v1.0.0) |
| `sahih-bukhari-10-adhan` | [Sahih al-Bukhari, Book 10: Call to Prayers / Adhan (603-875)](kbs/hadith/sahih-bukhari-10-adhan/README.md) | Hadith | Arabic, English | 278 | `openai/text-embedding-3-large` | `1024 • Cosine` | [`sahih-bukhari-10-adhan-v1.0.0`](https://github.com/warifmust/maktabah-knowledge-base/releases/tag/sahih-bukhari-10-adhan-v1.0.0) |

See [`catalog.json`](catalog.json) for the machine-readable registry of all KBs, and [`SETUP_GUIDE.md`](SETUP_GUIDE.md) for a step-by-step walkthrough with **Qdrant + n8n**.

## Compatible Agents & Platforms

- **No-code / native RAG platforms:** n8n, Agenta, Dify, Flowise, Open WebUI, AnythingLLM
- **Code-based agent frameworks:** LangChain, LlamaIndex, Strands, CrewAI, PydanticAI, Vercel AI SDK, or custom RAG apps
- **Note:** Desktop/coding agents (Claude Desktop, Codex, Gemini CLI) do not connect directly to vector databases out of the box and require an MCP server wrapper in front of the DB.

---

## Important: Query-Time Embedding Model

Pre-computed vectors are bound to the **exact embedding model and dimension** listed in each KB's `manifest.json`.
- To search a KB **without re-embedding**, embed user queries with the **same model and dimension** (e.g., `openai/text-embedding-3-large` with `dimensions: 1024`).
- Want to use a different model (e.g., local `BAAI/bge-m3`)? Every `.jsonl.gz` bundle also contains the clean, pre-chunked UTF-8 Arabic + English text and metadata, so you can re-embed it directly with your preferred model.

---

## How to Import (Plug-and-Play)

All importer scripts accept either a **local `.jsonl.gz` file** or a **direct GitHub Release HTTPS URL**. Replace `<host>`, `<port>`, `<username>`, `<password>`, and `<database>` with your own values (for example `localhost` or your server IP).

### 1. Qdrant
**Fastest (1-command `.snapshot` restore, zero Python needed):**
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_hisnul-muslim/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.snapshot"}'
```

**Or from the universal `.jsonl.gz` bundle** (zero pip dependencies):
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

---

### 2. Postgres / `pgvector` (and Agenta)
**With local `psql`:**
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

**Or directly into a `pgvector` Docker container (no local `psql` needed):**
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --docker-container <container> --user <username> --db <database>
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
  --host <host> --port <port>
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

## How These Knowledge Bases Are Built (Process Flow)

Every knowledge base in this repository goes through a verified ingestion, grounding, and packaging pipeline powered by [Agenta](https://github.com/warifmust/agenta) before release:

```text
Source PDF (Islamic text)
  └─▶ 1. Prepare & Trim       (remove cover/intro/transliteration-guide pages)
        └─▶ 2. Vision OCR     (clean UTF-8 Arabic with full harakat + English)
              └─▶ 3. Chunk & Embed  (Agenta RAG -> pgvector, 1024-dim Cosine)
                    └─▶ 4. Grounding & QA   (test with an Agenta agent)
                          └─▶ 5. Export & Verify  (.jsonl.gz + Qdrant .snapshot + SHA-256)
                                └─▶ 6. Publish Release  (GitHub Releases + catalog.json)
```

1. **Source Preparation:** Trim non-content pages (covers, tables of contents, transliteration guides) so only authentic source material and commentary are indexed.
2. **Vision OCR for Arabic Accuracy:** Plain PDF text extractors often scramble RTL Arabic letters or drop harakat. Each page is rendered and extracted via vision OCR (`agenta knowledge add --ocr ...`) with a page-1 preview check before processing the full book.
3. **Structure-Aware Chunking & Embedding (Agenta RAG):**
   - Numbered collections (e.g., *Hisnul Muslim*) use `--chunk-strategy entries` so each supplication stays atomic with its section header attached.
   - Multi-page commentary books (e.g., *An-Nawawi's 40 Hadith*) use `--chunk-strategy words` (350 words, 40-word overlap).
   - Chunks are embedded into `pgvector` using `openai/text-embedding-3-large` (`1024`-dim, Cosine).
4. **Grounding & Retrieval QA (Agenta Agent):** Before publishing, each KB is attached to a dedicated Agenta agent and tested against:
   - Exact Arabic + harakat and translation fidelity with page citations
   - Synonym and spelling variations (e.g., *sujud* / *sujood*)
   - Cross-lingual queries (e.g., Malay or Arabic queries against English + Arabic KBs)
   - Out-of-scope anti-hallucination checks (confirming the agent refuses to fabricate)
5. **Portable Export & Cross-DB Verification:** Exported from `pgvector` into a database-agnostic `.jsonl.gz` bundle, imported into **Qdrant** (zero re-embedding) to verify cross-DB portability and generate a 1-command `.snapshot`.
6. **Release & Catalog Update:** Heavy vector artifacts are uploaded to GitHub Releases with SHA-256 checksums, and `manifest.json` + `catalog.json` are updated in `git`.

---

## How to Export & Publish a New KB

1. **Export from `pgvector`:**
   ```bash
   python3 scripts/export_pgvector.py <kb-name> -o exports/<kb-name>-v1.0.0.jsonl.gz
   ```
2. **(Optional) Generate a Qdrant `.snapshot`:**
   ```bash
   python3 scripts/import_qdrant.py exports/<kb-name>-v1.0.0.jsonl.gz --url http://<host>:<port> --snapshot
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
    │   └── nawawi-40/
    │       ├── manifest.json
    │       └── README.md
    ├── fiqh/
    └── tafsir/
```

## License

Scripts and schemas in this repository are MIT-licensed (see [`LICENSE`](LICENSE)). Individual knowledge bases note their source editions and attribution in their respective `manifest.json` and `README.md`.
