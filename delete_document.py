import chromadb

client = chromadb.PersistentClient(path="vector_db/chroma")

# Get your existing collection
collection = client.get_collection(name="government_documents")

initial_count = collection.count()
document_path=input("pls Enter the document path to delete: ")

collection.delete(where={"document_path": document_path}
)

final_count = collection.count()
if final_count < initial_count:
    print(f"Document with path '{document_path}' has been deleted from the collection.")

else : 
    print(f"No document with path '{document_path}' was found in the collection.")

print(collection.count())