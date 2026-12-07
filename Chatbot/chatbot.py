from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = UnstructuredLoader(file_path = "kaveri-hospital-handbook.pdf")

docs = loader.load()

full_text = "\n".join(doc.page_content for doc in docs)

spliter = RecursiveCharacterTextSplitter(chunk_size = 1000,chunk_overlap = 200)

text_chnck = spliter.create_documents([full_text])

print(text_chnck[:100])