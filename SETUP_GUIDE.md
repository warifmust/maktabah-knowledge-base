# Maktabah Knowledge Base: Setup & Walkthrough Guide

> **Scope:** Practical setup walkthrough for plugging **Maktabah Knowledge Base** into your own vector database and AI agent (using **Hisnul Muslim** + **Qdrant** + **n8n** as the live example). Assumes basic familiarity with vector DBs and AI agents.

---

## 1. What Is Maktabah Knowledge Base?

**Maktabah Knowledge Base** (`https://github.com/warifmust/maktabah-knowledge-base`) is an open-source catalog of **plug-and-play Islamic knowledge bases** (Dua, Hadith, Fiqh, Tafsir) shipped with **pre-computed vector embeddings**.

Instead of every developer spending time cleaning PDFs, fixing broken Arabic OCR, chunking books, and paying to embed the same Islamic texts over and over, you download a verified bundle and plug it straight into your own vector database with **zero re-embedding**.

### Currently Available (12 KBs, including complete Sahih al-Bukhari Volume 1)
- `hisnul-muslim` (Dua, 223 chunks)
- `nawawi-40` (Hadith + commentary, 182 chunks)
- `sahih-bukhari-01-revelation` (Book 1, Hadiths 1-7, 10 chunks)
- `sahih-bukhari-02-belief` (Book 2, Hadiths 8-58, 51 chunks)
- `sahih-bukhari-03-knowledge` (Book 3, Hadiths 59-134, 77 chunks)
- `sahih-bukhari-04-wudu` (Book 4, Hadiths 135-247, 113 chunks)
- `sahih-bukhari-05-ghusl` (Book 5, Hadiths 248-293, 46 chunks)
- `sahih-bukhari-06-hayd` (Book 6, Hadiths 294-333, 37 chunks)
- `sahih-bukhari-07-tayammum` (Book 7, Hadiths 334-348, 16 chunks)
- `sahih-bukhari-08-salat` (Book 8, Hadiths 349-520, 168 chunks)
- `sahih-bukhari-09-prayer-times` (Book 9, Hadiths 522-602, 77 chunks)
- `sahih-bukhari-10-adhan` (Book 10, Hadiths 603-875, 278 chunks)

---

## 2. How Each Knowledge Base Was Built (My Process)

Briefly show the verified pipeline behind every release:

```text
Source Book (PDF / Verified Digital Text)
  -> 1. Trim non-content pages (covers, TOC, transliteration guides)
  -> 2. Clean Arabic extraction (Vision OCR for broken PDFs, or verified digital JSON for Hadith)
  -> 3. Chunk & Embed via Agenta RAG (pgvector, 1024-dim Cosine)
  -> 4. Grounding & QA with an Agenta agent (Arabic harakat, cross-lingual, anti-hallucination)
  -> 5. Export to neutral .jsonl.gz + import to Qdrant + generate .snapshot + SHA-256
  -> 6. Publish to GitHub Releases & update catalog.json
```

Key takeaway for viewers: **Arabic accuracy is verified before release**, and the exact same embeddings work across `pgvector`, Qdrant, ChromaDB, `sqlite-vec`, and any other vector DB.

---

## 3. Who This Is For (Compatible Agents & Platforms)

Make this clear up front so users know how it connects:

1. **Native RAG / No-Code Platforms (plug directly into your vector DB):**
   - **n8n**, **Agenta**, **Dify**, **Flowise**, **Open WebUI**, **AnythingLLM**
2. **Code-Based Agent Frameworks:**
   - **LangChain**, **LlamaIndex**, **Strands**, **CrewAI**, **PydanticAI**, **Vercel AI SDK**, or custom apps

*(Note: Desktop/coding agents like Claude Desktop, Codex, or Gemini CLI do not connect directly to vector DBs out of the box. They require an MCP server wrapper in front of the database.)*

---

## 4. Step-by-Step Setup (Example: Hisnul Muslim + Qdrant + n8n)

### Step 1: Open the Maktabah KB Repository
- Go to `https://github.com/warifmust/maktabah-knowledge-base`
- Show the **Available Knowledge Bases** table, `catalog.json`, and the **`hisnul-muslim-v1.0.0`** GitHub Release:
  - `hisnul-muslim-v1.0.0.jsonl.gz` (1.0 MB, universal format for any vector DB)
  - `hisnul-muslim-v1.0.0.snapshot` (2.0 MB, 1-command Qdrant restore)

### Step 2: Ensure You Have a Vector Database Running
- Have your target vector DB running (e.g., **Qdrant**, **Postgres + `pgvector`**, **ChromaDB**, or **`sqlite-vec`**).
- In this walkthrough, we use **Qdrant** running in Docker (`http://<host>:<port>`).

### Step 3: Import the Embeddings (Hisnul Muslim)
- **Fastest (1-command Qdrant snapshot restore):**
  ```bash
  curl -X PUT "http://<host>:<port>/collections/agenta_kb_hisnul-muslim/snapshots/recover" \
    -H "Content-Type: application/json" \
    -d '{"location": "https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.snapshot"}'
  ```
- **Or universal `.jsonl.gz` importer** (works for Qdrant, `pgvector`, ChromaDB, `sqlite-vec`):
  ```bash
  python3 scripts/import_qdrant.py \
    https://github.com/warifmust/maktabah-knowledge-base/releases/download/hisnul-muslim-v1.0.0/hisnul-muslim-v1.0.0.jsonl.gz \
    --url http://<host>:<port>
  ```
- Open the Qdrant Dashboard (`http://<host>:<port>/dashboard`) and show **`agenta_kb_hisnul-muslim`** (`223` points, `1024 • Cosine`) + inspect one point's payload.

#### Quick Note on the Embeddings Inside This Bundle
- **Dense vectors, `1024` dimensions, Cosine distance**, generated with **`openai/text-embedding-3-large`**.
- **Lightweight metadata** per chunk: `chunk_text` (header + Arabic with harakat + transliteration + English), `source`, `chunk_index`, and `metadata.page`.
- **Important rule:** Your query-time embedding node must use the **same model (`openai/text-embedding-3-large`) at `1024` dimensions**. Otherwise Qdrant rejects the query (`HTTP 400`) or similarity scores will not align.

### Step 4: Wire Up the n8n AI Agent (No Ingestion Flow Needed)
Start from a clean Retriever flow (**no Insert Data flow needed** since the embeddings are already imported):

```text
[When chat message received] -> [AI Agent]
                                   ├── Chat Model: OpenRouter Chat Model (e.g., qwen/qwen3.8-flash)
                                   ├── Memory: Simple Memory (optional)
                                   └── Tool: Qdrant Vector Store (Retrieve Documents as Tool)
                                               └── Embedding: Embeddings OpenAI
```

Configure these exact settings:
1. **`AI Agent` -> System Message:**
   - Instruct it to answer strictly from the retrieved Hisnul Muslim passages and always include Arabic with harakat, transliteration, English translation, and source citation. Never fabricate Arabic text.
2. **`Qdrant Vector Store` node:**
   - **Operation Mode:** `Retrieve Documents (As Tool for AI Agent)`
   - **Credential URL:** `http://qdrant:6333` (if same Docker network) or `http://<host>:<port>`
   - **Collection:** `agenta_kb_hisnul-muslim`
   - **Add Option -> Content Payload Key:** **`chunk_text`** *(critical: n8n defaults to `content`)*
   - **Limit:** `8` (leave Rerank OFF)
3. **`Embeddings OpenAI` node:**
   - **Credential:** OpenRouter (`https://openrouter.ai/api/v1`) or OpenAI API key
   - **Model:** `openai/text-embedding-3-large` (or `text-embedding-3-large`)
   - **Add Option -> Dimensions:** **`1024`** *(critical: defaults to 3072 if unset, causing HTTP 400)*

### Step 5: Test for 3 Rounds
Open n8n's **Chat** panel and run 3 distinct tests:

1. **Round 1 (Direct English query):**
   > `What dua should I say when waking up?`
   - Check that it pulls Ch. 1 (`#1`, `#2`, `#3`) with full Arabic harakat, transliteration, and English.
2. **Round 2 (Arabic/Islamic term query):**
   > `Dua al-istiftah`
   - Check that it pulls Ch. 16 (`#27`, `#28`, `#32`) accurately.
3. **Round 3 (Cross-lingual / spelling variation OR out-of-scope check):**
   > `Doa ketika sujud` *(tests Malay + `sujud` vs `sujood` spelling match)*
   - Optional anti-hallucination check: `What is the recipe for nasi lemak?` *(should politely refuse)*.

### Step 6: Cross-Check Against the Original Hisnul Muslim PDF
- Open the original `en_hisn_al-muslim.pdf` side-by-side with the n8n chat output:
  - Flip to **book page 3** (Chapter 1: *When waking up*, `#1`-`#3`) and **Chapter 16** (*Start of the prayer / Dua al-Istiftah*, `#27`-`#28`).
  - Visually verify the **Arabic letters & harakat**, **transliteration**, and **English translation** match the printed book word-for-word.

---

## 5. Wrap-Up / Call to Action
- Point viewers to `https://github.com/warifmust/maktabah-knowledge-base` to grab **Hisnul Muslim**, **An-Nawawi's 40 Hadith**, and **Sahih al-Bukhari Volume 1 (Books 1-10)** right away.
- Invite viewers to open a **GitHub Issue** to request new Islamic books or report any text/citation errors.
