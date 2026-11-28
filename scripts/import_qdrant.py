#!/usr/bin/env python3
"""Import a portable .jsonl.gz knowledge base bundle (local path or HTTP URL) into Qdrant."""
import argparse
import gzip
import hashlib
import io
import json
import urllib.error
import urllib.request


def qdrant_req(base_url: str, method: str, path: str, body=None, api_key=None):
    url = f"{base_url.rstrip('/')}{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["api-key"] = api_key
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def sanitize_name(name: str) -> str:
    s = "".join(c.lower() if (c.isascii() and (c.isalnum() or c in "_-")) else "_" for c in name)
    return s.strip("_") or hashlib.sha256(name.encode()).hexdigest()[:16]


def chunk_id_to_u64(cid: str) -> int:
    if len(cid) == 16:
        try:
            return int(cid, 16)
        except ValueError:
            pass
    return int(hashlib.sha256(cid.encode()).hexdigest()[:16], 16)


def open_bundle(source: str):
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=120) as resp:
            raw = resp.read()
        return gzip.open(io.BytesIO(raw), "rt", encoding="utf-8")
    return gzip.open(source, "rt", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Import a .jsonl.gz KB bundle into Qdrant")
    ap.add_argument("bundle", help="Local path or HTTPS URL to .jsonl.gz bundle")
    ap.add_argument("--url", default="http://127.0.0.1:6333", help="Qdrant base URL")
    ap.add_argument("--prefix", default="agenta_kb_", help="Collection name prefix")
    ap.add_argument("--api-key", default=None, help="Optional Qdrant API key")
    ap.add_argument("--snapshot", action="store_true", help="Also generate a Qdrant snapshot")
    args = ap.parse_args()

    with open_bundle(args.bundle) as f:
        manifest = json.loads(f.readline())
        assert manifest.get("_type") == "manifest", "First line must be a manifest object"
        chunks = [json.loads(line) for line in f if line.strip()]

    kb_name = manifest["name"]
    dim = int(manifest["dimension"])
    collection = f"{args.prefix}{sanitize_name(kb_name)}"
    registry = f"{args.prefix}__registry"

    # 1. Ensure registry collection exists
    code, _ = qdrant_req(args.url, "GET", f"/collections/{registry}", api_key=args.api_key)
    if code == 404:
        code, res = qdrant_req(
            args.url,
            "PUT",
            f"/collections/{registry}",
            {"vectors": {"size": 1, "distance": "Cosine"}},
            api_key=args.api_key,
        )
        assert code in (200, 201), f"Create registry failed: {code} {res}"

    # 2. Ensure KB collection exists
    code, _ = qdrant_req(args.url, "GET", f"/collections/{collection}", api_key=args.api_key)
    if code == 404:
        code, res = qdrant_req(
            args.url,
            "PUT",
            f"/collections/{collection}",
            {"vectors": {"size": dim, "distance": "Cosine"}},
            api_key=args.api_key,
        )
        assert code in (200, 201), f"Create collection failed: {code} {res}"

    # 3. Upsert points in batches of 100
    total = 0
    for i in range(0, len(chunks), 100):
        batch = chunks[i : i + 100]
        points = [
            {
                "id": chunk_id_to_u64(c["id"]),
                "vector": c["embedding"],
                "payload": {
                    "chunk_id": c["id"],
                    "source": c["source"],
                    "chunk_index": c["chunk_index"],
                    "chunk_text": c["text"],
                    "metadata": c["metadata"],
                    "created_at": c.get("created_at", ""),
                },
            }
            for c in batch
        ]
        code, res = qdrant_req(
            args.url,
            "PUT",
            f"/collections/{collection}/points?wait=true",
            {"points": points},
            api_key=args.api_key,
        )
        assert code == 200, f"Upsert batch failed: {code} {res}"
        total += len(points)

    # 4. Register KB metadata
    reg_id = int(hashlib.sha256(kb_name.encode()).hexdigest()[:16], 16)
    code, res = qdrant_req(
        args.url,
        "PUT",
        f"/collections/{registry}/points?wait=true",
        {
            "points": [
                {
                    "id": reg_id,
                    "vector": [0.0],
                    "payload": {
                        "id": collection,
                        "name": kb_name,
                        "embedder": manifest["embedder"],
                        "dimension": dim,
                        "created_at": manifest.get("created_at", ""),
                    },
                }
            ]
        },
        api_key=args.api_key,
    )
    assert code == 200, f"Registry upsert failed: {code} {res}"
    print(f"Imported '{kb_name}' -> Qdrant collection '{collection}' ({total} points, {dim}-dim Cosine)")

    if args.snapshot:
        code, res = qdrant_req(
            args.url, "POST", f"/collections/{collection}/snapshots?wait=true", api_key=args.api_key
        )
        assert code == 200, f"Snapshot failed: {code} {res}"
        snap_name = res["result"]["name"]
        print(f"Created Qdrant snapshot: {snap_name}")


if __name__ == "__main__":
    main()
