import hashlib

existing_hashes = set() #This stores hashes of previously processed documents.

def process_document(document):
    content_hash = hashlib.sha256(document.encode("utf-8")).hexdigest() #converts the text into a fixed-length hexadecimal hash.
    if content_hash in existing_hashes:
        return "Duplicate document - Skipped"
    
    existing_hashes.add(content_hash)
    return "New document - Process for embedding"


doc1 = "Patient has diabetes."
doc2 = "Patient has diabetes."
doc3 = "Patient has hypertension."

print(process_document(doc1))
print(process_document(doc2))
print(process_document(doc3))