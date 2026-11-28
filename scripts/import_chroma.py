#!/usr/bin/env python3
"""Import a portable .jsonl.gz knowledge base bundle into ChromaDB.

Requires: pip install chromadb
"""
import argparse
import gzip
import io
import json
import sys
import urllib.request


def open_bundle(source: str):
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=120) as resp:
            raw = resp.read()
        return gzip.open(io.BytesIO(raw), "rt", encoding="utf-8")
    return gzip.open(source, "rt", encoding="utf-8")


def sanitize_metadata(source: str, chunk_index: int, meta: dict) -> dict:
    """ChromaDB metadata values must be str, int, float, or bool."""
    out = {"source": str(source), "chunk_index": int(chunk_index)}
    for k, v in (meta or {}).items():
        if isinstance(v, (str, int, float, bool)):
            out[k] = v
        elif v is not None:
            out[k] = json.dumps(v, ensure_ascii=False)
    return out


def main():
    try:
        import chromadb
    except ImportError:
        sys.exit("chromadb is required. Install it with: pip install chromadb")

    ap = argparse.ArgumentParser(description="Import a .jsonl.gz KB bundle into ChromaDB")
    ap.add_argument("bundle", help="Local path or HTTPS URL to .jsonl.gz bundle")
    ap.add_argument("--path", default="./chroma_db", help="Local persistent ChromaDB directory (default: ./chroma_db)")
    ap.add_argument("--host", default=None, help="Remote ChromaDB HTTP host (overrides --path)")
    ap.add_argument("--port", type=int, default=8000, help="Remote ChromaDB HTTP port (default: 8000)")
    ap.add_argument("--collection", default=None, help="Override collection name (defaults to KB name)")
    args = ap.parse_args()

    with open_bundle(args.bundle) as f:
        manifest = json.loads(f.readline())
        assert manifest.get("_type") == "manifest", "First line must be a manifest object"
        chunks = [json.loads(line) for line in f if line.strip()]

    col_name = args.collection or manifest["name"]
    client = (
        chromadb.HttpClient(host=args.host, port=args.port)
        if args.host
        else chromadb.PersistentClient(path=args.path)
    )
    collection = client.get_or_create_collection(
        name=col_name,
        metadata={
            "hnsw:space": "cosine",
            "embedder": manifest["embedder"],
            "dimension": int(manifest["dimension"]),
        },
    )

    batch_size = 100
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        collection.upsert(
            ids=[c["id"] for c in batch],
            documents=[c["text"] for c in batch],
            embeddings=[c["embedding"] for c in batch],
            metadatas=[sanitize_metadata(c["source"], c["chunk_index"], c.get("metadata")) for c in batch],
        )

    target = f"http://{args.host}:{args.port}" if args.host else args.path
    print(
        f"Imported '{manifest['name']}' -> ChromaDB collection '{col_name}' at {target} "
        f"({len(chunks)} chunks, {manifest['dimension']}-dim Cosine)"
    )


if __name__ == "__main__":
    main()
