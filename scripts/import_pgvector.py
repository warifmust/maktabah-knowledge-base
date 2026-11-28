#!/usr/bin/env python3
"""Import a portable .jsonl.gz knowledge base bundle into Postgres/pgvector (Agenta schema)."""
import argparse
import gzip
import io
import json
import subprocess
import sys
import urllib.request
import uuid


def open_bundle(source: str):
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=120) as resp:
            raw = resp.read()
        return gzip.open(io.BytesIO(raw), "rt", encoding="utf-8")
    return gzip.open(source, "rt", encoding="utf-8")


def sql_escape(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def main():
    ap = argparse.ArgumentParser(description="Import a .jsonl.gz KB bundle into Postgres/pgvector")
    ap.add_argument("bundle", help="Local path or HTTPS URL to .jsonl.gz bundle")
    ap.add_argument("--database-url", default=None, help="Postgres URL (uses local `psql`)")
    ap.add_argument("--docker-container", default=None, help="Run psql inside a Docker container")
    ap.add_argument("--user", default="agenta")
    ap.add_argument("--db", default="agenta")
    args = ap.parse_args()

    if not args.database_url and not args.docker_container:
        sys.exit("Specify either --database-url or --docker-container.")

    with open_bundle(args.bundle) as f:
        manifest = json.loads(f.readline())
        assert manifest.get("_type") == "manifest", "First line must be a manifest object"
        chunks = [json.loads(line) for line in f if line.strip()]

    dim = int(manifest["dimension"])
    kb_id = str(uuid.uuid4())
    kb_name = manifest["name"]
    embedder = manifest["embedder"]
    created_at = manifest.get("created_at", "")

    sql_lines = [
        "BEGIN;",
        "CREATE EXTENSION IF NOT EXISTS vector;",
        """CREATE TABLE IF NOT EXISTS knowledge_bases (
            id TEXT PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            embedder TEXT NOT NULL,
            dimension INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );""",
        f"""CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id TEXT PRIMARY KEY,
            kb_id TEXT NOT NULL REFERENCES knowledge_bases(id) ON DELETE CASCADE,
            source TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            chunk_text TEXT NOT NULL,
            embedding vector({dim}) NOT NULL,
            metadata JSONB NOT NULL DEFAULT '{{}}',
            created_at TEXT NOT NULL
        );""",
        "CREATE INDEX IF NOT EXISTS idx_knowledge_chunks_embedding ON knowledge_chunks USING hnsw (embedding vector_cosine_ops);",
        "CREATE INDEX IF NOT EXISTS idx_knowledge_chunks_kb ON knowledge_chunks(kb_id);",
        f"""INSERT INTO knowledge_bases (id, name, embedder, dimension, created_at)
            VALUES ({sql_escape(kb_id)}, {sql_escape(kb_name)}, {sql_escape(embedder)}, {dim}, {sql_escape(created_at)})
            ON CONFLICT (name) DO NOTHING;""",
    ]

    for c in chunks:
        vec_lit = "[" + ",".join(str(x) for x in c["embedding"]) + "]"
        meta_lit = json.dumps(c.get("metadata", {}), ensure_ascii=False)
        sql_lines.append(
            "INSERT INTO knowledge_chunks (id, kb_id, source, chunk_index, chunk_text, embedding, metadata, created_at) "
            f"SELECT {sql_escape(c['id'])}, id, {sql_escape(c['source'])}, {int(c['chunk_index'])}, "
            f"{sql_escape(c['text'])}, {sql_escape(vec_lit)}::vector, {sql_escape(meta_lit)}::jsonb, "
            f"{sql_escape(c.get('created_at', created_at))} "
            f"FROM knowledge_bases WHERE name = {sql_escape(kb_name)} "
            "ON CONFLICT (id) DO NOTHING;"
        )

    sql_lines.append("COMMIT;")
    sql_script = "\n".join(sql_lines)

    if args.docker_container:
        cmd = ["docker", "exec", "-i", args.docker_container, "psql", "-v", "ON_ERROR_STOP=1", "-U", args.user, "-d", args.db]
    else:
        cmd = ["psql", "-v", "ON_ERROR_STOP=1", args.database_url]

    subprocess.run(cmd, input=sql_script, text=True, check=True)
    print(f"Imported '{kb_name}' into pgvector ({len(chunks)} chunks, {dim}-dim, {embedder})")


if __name__ == "__main__":
    main()
