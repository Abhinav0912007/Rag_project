from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(separator="", chunk_size=10, chunk_overlap=1)

data = TextLoader("notes.txt")
documents = data.load()
chunk = splitter.split_documents(documents)
print(len(chunk))
for i in chunk:
    print(i.page_content)   
