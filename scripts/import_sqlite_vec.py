#!/usr/bin/env python3
"""Import a portable .jsonl.gz knowledge base bundle into SQLite with sqlite-vec.

Requires: pip install sqlite-vec
"""
import argparse
import gzip
import io
import json
import sqlite3
import struct
import sys
import urllib.request


def open_bundle(source: str):
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=120) as resp:
            raw = resp.read()
        return gzip.open(io.BytesIO(raw), "rt", encoding="utf-8")
    return gzip.open(source, "rt", encoding="utf-8")


def serialize_f32(vec) -> bytes:
    return struct.pack(f"{len(vec)}f", *vec)


def main():
    try:
        import sqlite_vec
    except ImportError:
        sys.exit("sqlite-vec is required. Install it with: pip install sqlite-vec")

    ap = argparse.ArgumentParser(description="Import a .jsonl.gz KB bundle into sqlite-vec")
    ap.add_argument("bundle", help="Local path or HTTPS URL to .jsonl.gz bundle")
    ap.add_argument("--db", default="./maktabah.db", help="SQLite database file path (default: ./maktabah.db)")
    args = ap.parse_args()

    with open_bundle(args.bundle) as f:
        manifest = json.loads(f.readline())
        assert manifest.get("_type") == "manifest", "First line must be a manifest object"
        chunks = [json.loads(line) for line in f if line.strip()]

    kb_name = manifest["name"]
    dim = int(manifest["dimension"])
    embedder = manifest["embedder"]
    created_at = manifest.get("created_at", "")

    conn = sqlite3.connect(args.db)
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)

    cur = conn.cursor()
    cur.executescript(
        f"""
        CREATE TABLE IF NOT EXISTS knowledge_bases (
            name TEXT PRIMARY KEY,
            embedder TEXT NOT NULL,
            dimension INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            rowid INTEGER PRIMARY KEY AUTOINCREMENT,
            id TEXT UNIQUE NOT NULL,
            kb_name TEXT NOT NULL,
            source TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            chunk_text TEXT NOT NULL,
            metadata TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE IF NOT EXISTS vec_chunks USING vec0(
            chunk_rowid INTEGER PRIMARY KEY,
            embedding float[{dim}] distance_metric=cosine
        );
        """
    )

    cur.execute(
        "INSERT OR REPLACE INTO knowledge_bases (name, embedder, dimension, created_at) VALUES (?, ?, ?, ?)",
        (kb_name, embedder, dim, created_at),
    )

    inserted = 0
    for c in chunks:
        cur.execute(
            """INSERT OR IGNORE INTO knowledge_chunks
               (id, kb_name, source, chunk_index, chunk_text, metadata)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                c["id"],
                kb_name,
                c["source"],
                int(c["chunk_index"]),
                c["text"],
                json.dumps(c.get("metadata", {}), ensure_ascii=False),
            ),
        )
        if cur.rowcount > 0:
            rowid = cur.lastrowid
            cur.execute(
                "INSERT INTO vec_chunks (chunk_rowid, embedding) VALUES (?, ?)",
                (rowid, serialize_f32(c["embedding"])),
            )
            inserted += 1

    conn.commit()
    conn.close()
    print(f"Imported '{kb_name}' -> {args.db} ({inserted} new chunks, {dim}-dim Cosine, {embedder})")


if __name__ == "__main__":
    main()
