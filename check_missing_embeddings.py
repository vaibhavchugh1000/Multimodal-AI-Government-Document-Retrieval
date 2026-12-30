
from pathlib import Path
from vector_store import collection

DOCUMENTS_DIR = Path("data/documents")


def check_missing_embeddings():

    all_files = [f for f in DOCUMENTS_DIR.iterdir() if f.is_file()]
    pdf_files = [f for f in all_files if f.suffix.lower() == ".pdf"]
     
    # Retrieve existing ChromaDB records
    result = collection.get(
        include=["metadatas", "embeddings"]
    )

    metadatas = result["metadatas"] or []
    embeddings = result["embeddings"]

    stored = []
    missing = []

    print("\n========== DOCUMENT EMBEDDING CHECK ==========\n")

    for pdf_path in pdf_files:

        found_embeddings = 0

        for metadata, embedding in zip(metadatas, embeddings):

            stored_path = metadata.get("document_path", "")
            stored_name = metadata.get("document_name", "")

            # Match using filename, ignoring directory differences
            if (
                Path(str(stored_path)).name.lower() == pdf_path.name.lower()
                or str(stored_name).lower() == pdf_path.name.lower()
            ):
                if embedding is not None and len(embedding) > 0:
                    found_embeddings += 1

        if found_embeddings > 0:
            stored.append(pdf_path.name)
            print(f"[FOUND]   {pdf_path.name} - {found_embeddings} embeddings")
        else:
            missing.append(pdf_path.name)
            print(f"[MISSING] {pdf_path.name} - No embeddings found")

    print("\n=============== SUMMARY ===============")
    print(f"Total files in folder : {len(all_files)}")
    print(f"Total PDF files       : {len(pdf_files)}")
    print(f"Found with embeddings : {len(stored)}")
    print(f"Missing embeddings    : {len(missing)}")

    if missing:
        print("\nFiles without embeddings:")
        for filename in missing:
            print(f" - {filename}")

    print("=======================================")


if __name__ == "__main__":
    check_missing_embeddings()
