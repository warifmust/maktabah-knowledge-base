#!/usr/bin/env python3
"""Export an Agenta pgvector knowledge base to a portable .jsonl.gz bundle."""
import argparse
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def psql_query(container: str, user: str, db: str, sql: str) -> str:
    cmd = ["docker", "exec", container, "psql", "-U", user, "-d", db, "-t", "-A", "-c", sql]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return res.stdout


def main():
    ap = argparse.ArgumentParser(description="Export a pgvector KB to portable .jsonl.gz")
    ap.add_argument("kb_name", help="Knowledge base name in pgvector")
    ap.add_argument("-o", "--output", required=True, help="Output .jsonl.gz path")
    ap.add_argument("--container", default="pgvector")
    ap.add_argument("--user", default="agenta")
    ap.add_argument("--db", default="agenta")
    args = ap.parse_args()

    safe_name = args.kb_name.replace("'", "''")
    kb_raw = psql_query(
        args.container,
        args.user,
        args.db,
        f"SELECT row_to_json(t) FROM (SELECT id, name, embedder, dimension, created_at FROM knowledge_bases WHERE name = '{safe_name}') t;",
    ).strip()
    if not kb_raw:
        sys.exit(f"Knowledge base '{args.kb_name}' not found.")
    kb = json.loads(kb_raw)

    rows_raw = psql_query(
        args.container,
        args.user,
        args.db,
        f"""SELECT json_build_object(
              'id', id,
              'source', source,
              'chunk_index', chunk_index,
              'text', chunk_text,
              'metadata', metadata,
              'embedding', embedding::text,
              'created_at', created_at
            )::text
            FROM knowledge_chunks
            WHERE kb_id = '{kb['id']}'
            ORDER BY chunk_index;""",
    )

    chunks = []
    for line in rows_raw.splitlines():
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        row["embedding"] = json.loads(row["embedding"])
        chunks.append(row)

    manifest = {
        "_type": "manifest",
        "format_version": "1",
        "name": kb["name"],
        "embedder": kb["embedder"],
        "dimension": kb["dimension"],
        "distance": "cosine",
        "chunk_count": len(chunks),
        "created_at": kb["created_at"],
    }

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(out, "wt", encoding="utf-8") as f:
        f.write(json.dumps(manifest, ensure_ascii=False) + "\n")
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    size_kb = out.stat().st_size / 1024
    print(f"Exported '{kb['name']}': {len(chunks)} chunks ({kb['dimension']}-dim, {kb['embedder']})")
    print(f"File: {out} ({size_kb:.1f} KB)")
    print(f"SHA256: {sha}")


if __name__ == "__main__":
    main()
