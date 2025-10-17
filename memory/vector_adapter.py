"""
vector_adapter.py
Adapter for vector memory. Provides simple store/search API with provenance pointers.
Default: file-backed simple index; swap in chromadb/faiss later.
"""
import os
import json
import time
from typing import List, Dict
from uuid import uuid4

DATA_DIR = os.path.join("data", "vectors")
os.makedirs(DATA_DIR, exist_ok=True)
INDEX_PATH = os.path.join(DATA_DIR, "index.json")

try:
    import numpy as np
except Exception:
    np = None

def _load_index():
    if not os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, "w", encoding="utf-8") as fh:
            json.dump({"items": []}, fh)
    with open(INDEX_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)

def _save_index(idx):
    with open(INDEX_PATH, "w", encoding="utf-8") as fh:
        json.dump(idx, fh)

def add_vector(embedding: List[float], metadata: Dict, provenance_id: str):
    idx = _load_index()
    item = {
        "id": str(uuid4()),
        "embedding": embedding,
        "metadata": metadata or {},
        "provenance_id": provenance_id,
        "ts": int(time.time())
    }
    idx["items"].append(item)
    _save_index(idx)
    return item["id"]

def _cosine(a, b):
    if not np:
        dot = sum(x*y for x,y in zip(a,b))
        na = sum(x*x for x in a) ** 0.5
        nb = sum(x*x for x in b) ** 0.5
        return dot / (na*nb+1e-12)
    a = np.array(a)
    b = np.array(b)
    return float(a.dot(b) / (np.linalg.norm(a)*np.linalg.norm(b)+1e-12))

def query_vector(q_embedding: List[float], top_k=10):
    idx = _load_index()
    scores = []
    for it in idx["items"]:
        try:
            score = _cosine(q_embedding, it["embedding"])
            scores.append((score, it))
        except Exception:
            continue
    scores.sort(key=lambda x: x[0], reverse=True)
    return [{"score": s, "id": it["id"], "metadata": it["metadata"], "provenance_id": it["provenance_id"]} for s, it in scores[:top_k]]
