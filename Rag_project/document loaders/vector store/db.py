from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_community.vectorstores import Chroma
load_dotenv()

from langchain_core.documents import Document

docs = [
    Document(
        page_content="Python is widely used in Artificial Intelligence.",
        metadata={"source": "AI_book"}
    ),
    Document(
        page_content="Pandas is used for data analysis in Python.",
        metadata={"source": "DataScience_book"}
    ),
    Document(
        page_content="Neural networks are used in deep learning.",
        metadata={"source": "DL_book"}
    ),

]
embedding_model  = MistralAIEmbeddings(
    model="mistral-embed"
)
vectorstore = Chroma.from_documents(documents=docs, embedding=embedding_model,persist_directory="chroma_db")
result=vectorstore.similarity_search("What is Python used for?",k=2)
for r in result:
    print(r.page_content)
    print(r.metadata)
retriver = vectorstore.as_retriever()
docs = retriver.invoke("explain deep learning")

for doc in docs:
    print(doc.page_content)
    print(doc.metadata)




