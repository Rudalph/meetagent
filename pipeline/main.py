from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document

# Initialize embeddings + persistent vector DB
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"   # shared with file_1
)

# Text splitter
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500)

while True:
    new_data = input("Enter data/context: ")

    # Convert input string into a Document
    new_doc = [Document(page_content=new_data)]

    # Split into chunks
    new_docs = text_splitter.split_documents(new_doc)

    # Add to vector DB
    vectorstore.add_documents(new_docs)

    print(f"✅ Added {len(new_docs)} new chunks to Chroma DB")
