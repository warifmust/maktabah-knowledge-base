# Riyad as-Salihin, Book 0: The Book of Miscellany (Kitab al-Muqaddimat)

- **Author:** Imam Yahya ibn Sharaf al-Nawawi
- **Category:** Hadith
- **Hadith Range:** `1-679` (aligned 1-to-1 with `sunnah.com/riyadussalihin:1` through `679`)
- **Languages:** Arabic (verified digital UTF-8 text) + English translation
- **Chunks:** `717` entry chunks with structured metadata (`100%` metadata coverage)
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)
- **QA Report:** [QA.md](QA.md) (`10 / 10` passed, verified against Sunnah.com)

Covers foundational chapters including Sincerity and Purity of Intention, Repentance, Patience, Truthfulness, Watchfulness (Muraqaba), Piety (Taqwa), Certainty and Trust in Allah, and core prophetic manners.

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_riyad-as-salihin-00-miscellany/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/riyad-as-salihin-00-miscellany-v1.0.0/riyad-as-salihin-00-miscellany-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/riyad-as-salihin-00-miscellany-v1.0.0/riyad-as-salihin-00-miscellany-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/riyad-as-salihin-00-miscellany-v1.0.0/riyad-as-salihin-00-miscellany-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/riyad-as-salihin-00-miscellany-v1.0.0/riyad-as-salihin-00-miscellany-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/riyad-as-salihin-00-miscellany-v1.0.0/riyad-as-salihin-00-miscellany-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
