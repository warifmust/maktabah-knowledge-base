# Sahih al-Bukhari, Book 2: Belief (Kitab al-Iman)

- **Author:** Imam Muhammad ibn Isma'il al-Bukhari
- **Category:** Hadith
- **Hadith Range:** `8-58`
- **Languages:** Arabic (verified digital text with full harakat & isnad) + English translation
- **Chunks:** `51` entry chunks
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_sahih-bukhari-02-belief/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-02-belief-v1.0.0/sahih-bukhari-02-belief-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-02-belief-v1.0.0/sahih-bukhari-02-belief-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-02-belief-v1.0.0/sahih-bukhari-02-belief-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-02-belief-v1.0.0/sahih-bukhari-02-belief-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-02-belief-v1.0.0/sahih-bukhari-02-belief-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
