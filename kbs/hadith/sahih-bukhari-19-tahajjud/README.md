# Sahih al-Bukhari, Book 19: Prayer at Night (Kitab al-Tahajjud)

- **Author:** Imam Muhammad ibn Isma'il al-Bukhari
- **Category:** Hadith
- **Hadith Range:** `1120-1187` (`63` hadiths)
- **Languages:** Arabic (verified digital text with full harakat & isnad) + English translation
- **Chunks:** `63` entry chunks with structured metadata (`100%` metadata coverage)
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)
- **QA Report:** [QA.md](QA.md) (`10 / 10` passed, verified against Sunnah.com)

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_sahih-bukhari-19-tahajjud/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-19-tahajjud-v1.0.0/sahih-bukhari-19-tahajjud-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-19-tahajjud-v1.0.0/sahih-bukhari-19-tahajjud-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-19-tahajjud-v1.0.0/sahih-bukhari-19-tahajjud-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-19-tahajjud-v1.0.0/sahih-bukhari-19-tahajjud-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/sahih-bukhari-19-tahajjud-v1.0.0/sahih-bukhari-19-tahajjud-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
