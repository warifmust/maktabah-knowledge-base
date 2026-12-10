# Sahih al-Bukhari, Book 20: Virtues of Prayer at Masjid Makkah and Madinah

- **Author:** Imam Muhammad ibn Isma'il al-Bukhari
- **Category:** Hadith
- **Hadith Range:** `1188-1197` (`9` hadiths)
- **Languages:** Arabic (verified digital text with full harakat & isnad) + English translation
- **Chunks:** `9` entry chunks with structured metadata (`100%` metadata coverage)
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)
- **QA Report:** [QA.md](QA.md) (`8 / 8` passed, verified against Sunnah.com)

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_sahih-bukhari-20-makkah-madinah-prayer/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0/sahih-bukhari-20-makkah-madinah-prayer-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
