# Sahih al-Bukhari, Book 1: Revelation (Kitab Bad' al-Wahy)

- **Author:** Imam Muhammad ibn Isma'il al-Bukhari
- **Category:** Hadith
- **Hadith Range:** `1-7`
- **Languages:** Arabic (verified digital text with full harakat & isnad) + English translation
- **Chunks:** `10` entry chunks
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_sahih-bukhari-01-revelation/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-01-revelation-v1.0.0/sahih-bukhari-01-revelation-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-01-revelation-v1.0.0/sahih-bukhari-01-revelation-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-01-revelation-v1.0.0/sahih-bukhari-01-revelation-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-01-revelation-v1.0.0/sahih-bukhari-01-revelation-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-01-revelation-v1.0.0/sahih-bukhari-01-revelation-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
