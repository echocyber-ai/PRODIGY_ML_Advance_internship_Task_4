import streamlit as st
import os
from dotenv import load_dotenv

# LangChain Imports
from langchain_community.document_loaders import WikipediaLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

# 1. Load Environment Variables (API Key & Telemetry Opt-Out)
load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    st.error("⚠️ GOOGLE_API_KEY not found in .env file. Please generate a new one.")

# 2. UI Setup
st.set_page_config(page_title="RAG Chatbot", page_icon="🧠")
st.title("🧠 Context-Aware Wikipedia Bot")

# 3. Initialize Memory & Vector Store in Session State
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 4. Sidebar: Document Loading
with st.sidebar:
    st.header("📚 Load Knowledge Base")
    topic = st.text_input("Enter a Wikipedia Topic:")
    
    if st.button("Build Database"):
        if topic:
            with st.spinner("Scraping Wikipedia & Building Vector DB..."):
                try:
                    loader = WikipediaLoader(query=topic, load_max_docs=1)
                    docs = loader.load()
                    
                    if docs:
                        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                        chunks = text_splitter.split_documents(docs)
                        
                        # Fix #1: Force CPU to prevent Mac Apple Silicon crash
                        embeddings = HuggingFaceEmbeddings(
                            model_name="all-MiniLM-L6-v2", 
                            model_kwargs={'device': 'cpu'}
                        )
                        st.session_state.vector_store = Chroma.from_documents(chunks, embeddings)
                        st.success(f"✅ Ready! Ask me about {topic}")
                    else:
                        st.error("No Wikipedia page found.")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Enter a topic first.")

# 5. Main Chat Interface
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. Handle User Input
user_question = st.chat_input("Ask a question...")

if user_question:
    with st.chat_message("user"):
        st.markdown(user_question)
    st.session_state.chat_history.append({"role": "user", "content": user_question})

    with st.chat_message("assistant"):
        if st.session_state.vector_store is None:
            st.warning("⚠️ Please build the database from the sidebar first!")
        else:
            with st.spinner("Thinking..."):
                try:
                    # Fix #2 & #3: Use stable gemini-pro and convert system messages
                    llm = ChatGoogleGenerativeAI(
                        model="gemini-pro", 
                        temperature=0.3,
                        convert_system_message_to_human=True
                    )
                    
                    chain = ConversationalRetrievalChain.from_llm(
                        llm=llm,
                        retriever=st.session_state.vector_store.as_retriever(search_kwargs={"k": 3}),
                        memory=st.session_state.memory
                    )
                    
                    response = chain.invoke({"question": user_question})
                    answer = response["answer"]
                    
                    st.markdown(answer)
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    
                except Exception as e:
                    st.error(f"Error generating response: {e}")