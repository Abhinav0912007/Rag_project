from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=1)

data = PyPDFLoader("document loaders/GRU.pdf")
documents = data.load()
chunk = splitter.split_documents(documents)
print(len(chunk))