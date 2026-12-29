
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parents[2]
DOCS_DIR = BASE_DIR / "client_docs"
DATA_DIR = Path(__file__).resolve().parents[1] / "data"

MANIFEST_FILE = DATA_DIR / "manifest.json"
CHUNKS_FILE = DATA_DIR / "chunks.json"


def calculate_hash(content):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def split_into_chunks(text, chunk_size=500, overlap=80):
    text = " ".join(text.split())

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def load_json(path, default):
    if path.exists():
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    return default


def ingest_documents():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    manifest = load_json(MANIFEST_FILE, {})
    all_chunks = load_json(CHUNKS_FILE, [])

    if not isinstance(manifest, dict):
        manifest = {}

    if not isinstance(all_chunks, list):
        all_chunks = []

    updated = 0
    skipped = 0
    current_files = set()

    for file_path in DOCS_DIR.glob("*.txt"):
        filename = file_path.name
        current_files.add(filename)

        content = file_path.read_text(encoding="utf-8")
        file_hash = calculate_hash(content)

        if manifest.get(filename, {}).get("hash") == file_hash:
            skipped += 1
            continue

        # Remove old chunks belonging to this document.
        all_chunks = [
            chunk for chunk in all_chunks
            if chunk.get("source") != filename
        ]

        lines = content.splitlines()

        metadata = {
            "client": "Demo Support Company",
            "source": filename,
            "category": "General",
            "version": "1",
        }

        for line in lines:
            if ":" not in line:
                continue

            key, value = line.split(":", 1)
            key = key.strip().upper()
            value = value.strip()

            if key == "CLIENT":
                metadata["client"] = value
            elif key == "CATEGORY":
                metadata["category"] = value
            elif key == "VERSION":
                metadata["version"] = value

        # Remove metadata lines from the document text.
        body = "\n".join(
            line for line in lines
            if not line.strip().startswith(
                ("CLIENT:", "DOCUMENT:", "CATEGORY:", "VERSION:")
            )
        )

        text_chunks = split_into_chunks(body)

        for index, chunk_text in enumerate(text_chunks):
            all_chunks.append({
                "id": f"{filename}_{index}",
                "text": chunk_text,
                "source": filename,
                "chunk_index": index,
                "metadata": metadata,
                "content_hash": file_hash,
            })

        manifest[filename] = {
            "hash": file_hash,
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "metadata": metadata,
            "chunk_count": len(text_chunks),
        }

        updated += 1
        print(f"Indexed: {filename} ({len(text_chunks)} chunks)")

    # Remove records for documents that no longer exist.
    deleted_files = set(manifest.keys()) - current_files

    for filename in deleted_files:
        manifest.pop(filename, None)

    if deleted_files:
        all_chunks = [
            chunk for chunk in all_chunks
            if chunk.get("source") not in deleted_files
        ]

        print("Removed deleted documents:", sorted(deleted_files))

    with open(MANIFEST_FILE, "w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)

    with open(CHUNKS_FILE, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, indent=4)

    print("\nIngestion completed!")
    print("New or updated documents:", updated)
    print("Unchanged documents skipped:", skipped)
    print("Total indexed chunks:", len(all_chunks))


if __name__ == "__main__":
    ingest_documents()
