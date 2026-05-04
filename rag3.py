from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain_core.documents import Document
from youtube_transcript_api import YouTubeTranscriptApi

# Step 1: Get YouTube transcript
video_id = "YOUR_VIDEO_ID"  # e.g. dQw4w9WgXcQ

transcript = YouTubeTranscriptApi.get_transcript(video_id)

# Step 2: Convert transcript to documents
docs = [Document(page_content=snippet["text"]) for snippet in transcript]

# Step 3: Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(docs)

print(f"{len(chunks)} chunks created")

# Step 4: Create embeddings + vector store
embeddings = HuggingFaceEmbeddings()

vectorstore = FAISS.from_documents(chunks, embeddings)

print("Vector store created")

# Step 5: Create Retrieval QA chain
qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(model="gpt-3.5-turbo", temperature=0),
    retriever=vectorstore.as_retriever(search_kwargs={"k": 4}),
    return_source_documents=True
)

# Step 6: Ask question
query = input("Ask your question: ")

result = qa_chain({"query": query})

print("\nAnswer:\n", result["result"])