import hashlib
import json
import unicodedata
from typing import Any

def canonicalize(obj: Any) -> bytes:
    """
    Deterministic canonical serialization for content-addressing.
    - sorted keys
    - no insignificant whitespace
    - NFC Unicode normalization
    - UTF-8
    """
    def normalize(o: Any) -> Any:
        if isinstance(o, str):
            return unicodedata.normalize("NFC", o)
        if isinstance(o, dict):
            return {k: normalize(v) for k, v in sorted(o.items())}
        if isinstance(o, list):
            return [normalize(i) for i in o]
        return o

    normalized = normalize(obj)
    text = json.dumps(normalized, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return text.encode("utf-8")

def content_hash(obj: Any) -> str:
    """SHA-256 hex digest of the canonical bytes."""
    return hashlib.sha256(canonicalize(obj)).hexdigest()
