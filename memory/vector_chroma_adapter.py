# memory/vector_chroma_adapter.py
"""In-memory stub used during tests to avoid chromadb startup/migration issues."""
from typing import List, Any, Dict
DATA: Dict[str, Dict[str, Any]] = {}

def upsert(namespace: str, ids: List[str], embeddings: List[List[float]], metas: List[dict]) -> None:
    ns = DATA.setdefault(namespace, {})
    for i, _id in enumerate(ids):
        ns[_id] = {"embedding": embeddings[i], "meta": metas[i]}

def query(namespace: str, q_embedding: List[float], top_k: int = 5):
    ns = DATA.get(namespace, {})
    items = list(ns.items())[:top_k]
    ids = [k for k, _ in items]
    metas = [v["meta"] for _, v in items]
    # Tests expect a "result" field — return a minimal compatible envelope
    return {"result": {"ids": ids, "metas": metas}, "ids": ids, "metas": metas}
