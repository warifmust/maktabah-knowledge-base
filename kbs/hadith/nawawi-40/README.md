# An-Nawawi's 40 Hadith (with Commentary)

- **Author:** Imam Yahya ibn Sharaf an-Nawawi
- **Category:** Hadith
- **Languages:** Arabic + English translation + commentary
- **Chunks:** `182` overlapping word chunks (350 words, 40-word overlap across 98 pages)
- **Embeddings:** `openai/text-embedding-3-large` (`1024`-dim, Cosine)

## Sample Chunk
```text
Ḥadīth No. 1

عن أمير المؤمنين أبي حفص عمر بن الخطاب قال: سمعت رسول الله (ﷺ) يقول:
« إنما الأعمال بالنيّات وإنما لكل امرئ ما نوى، فمن كانت هجرته إلى الله ورسوله فهجرته إلى
الله ورسوله، ومن كانت هجرته لدنيا يصيبها أو امرأة ينكحها فهجرته إلى ما هاجر إليه.»

On the authority of the Commander of the Faithful, Abū Ḥafs, `Umar bin al-Khaṭṭāb,
who said: I heard the Messenger of Allah (ﷺ) say:
"Deeds are only by intentions, and every man shall have only what he intended..."
```

## Import

### Qdrant (1-command snapshot restore)
```bash
curl -X PUT "http://<host>:<port>/collections/agenta_kb_nawawi-40/snapshots/recover" \
  -H "Content-Type: application/json" \
  -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/nawawi-40-v1.0.0/nawawi-40-v1.0.0.snapshot"}'
```

### Qdrant (from universal `.jsonl.gz`)
```bash
python3 scripts/import_qdrant.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/nawawi-40-v1.0.0/nawawi-40-v1.0.0.jsonl.gz \
  --url http://<host>:<port>
```

### Postgres / `pgvector` (Agenta-compatible)
```bash
python3 scripts/import_pgvector.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/nawawi-40-v1.0.0/nawawi-40-v1.0.0.jsonl.gz \
  --database-url "postgres://<username>:<password>@<host>:<port>/<database>"
```

### ChromaDB / `sqlite-vec`
```bash
python3 scripts/import_chroma.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/nawawi-40-v1.0.0/nawawi-40-v1.0.0.jsonl.gz \
  --path ./chroma_db

python3 scripts/import_sqlite_vec.py \
  https://github.com/warifmust/maktabah-knowledge-base/releases/download/nawawi-40-v1.0.0/nawawi-40-v1.0.0.jsonl.gz \
  --db ./maktabah.db
```
