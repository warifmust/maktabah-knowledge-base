# Hisnul Muslim (Fortress of the Muslim)

- **Author:** Sa'id ibn 'Ali ibn Wahf al-Qahtani
- **Category:** Dua & Dhikr
- **Languages:** Arabic (with full harakat) + Transliteration + English
- **Chunks:** `223` structured supplication entries (1 entry per chunk, with running section header attached)
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)

## Sample Chunk
```text
1. When waking up (1)
اَلْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا وَإِلَيْهِ النُّشُورُ.
Alhamdu lillahil-lathee ahyana baAAada ma amatana wa-ilayhin-nushoor.
'All praise is for Allah who gave us life after having taken it from us and unto Him is the resurrection.'
```

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_hisnul-muslim/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
