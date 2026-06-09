from chatbot.loader import load_documents
from chatbot.splitter import split_documents
from chatbot.embeddings import create_vectorstore

FILE_PATH = "Data/knowledge_base.txt"  # make sure folder name matches exactly


def build_vectorstore():
    """
    Full pipeline: Load → Split → Embed → Store FAISS
    """

    try:
        print("\n[STEP 1] Loading documents...")
        docs = load_documents(FILE_PATH)

        if not docs:
            raise ValueError("No documents loaded from file.")

        print(f"[SUCCESS] Documents loaded: {len(docs)}")

        print("\n[STEP 2] Splitting documents...")
        chunks = split_documents(docs)

        if not chunks:
            raise ValueError("No chunks created from documents.")

        print(f"[SUCCESS] Chunks created: {len(chunks)}")

        print("\n[STEP 3] Creating vector database...")
        vectorstore = create_vectorstore(chunks)

        print("[SUCCESS] Vector database created successfully!")

        return vectorstore

    except Exception as e:
        print(f"[ERROR] Vectorstore creation failed: {str(e)}")
        raise


if __name__ == "__main__":
    build_vectorstore()