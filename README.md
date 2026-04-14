# PRODIGY_ML_Advance_internship_Task4

## 📌 Objective
The goal of this project is to build an interactive, Context-Aware AI Chatbot using Retrieval-Augmented Generation (RAG). By connecting Google's Gemini Large Language Model directly to Wikipedia, the chatbot can ground its answers in real-time factual data, preventing AI hallucinations.

## 📊 Data Source & Context Retrieval
**Source:** Live Wikipedia Database (via LangChain API)

**1. Dynamic Data Fetching:**
Unlike traditional static datasets, this project utilizes a live retriever. When a user asks a question (e.g., "Food Panda"), the pipeline actively searches Wikipedia, downloads the most relevant article content, and uses it as the foundational context for the AI.

**2. Context Injection:**
To ensure the LLM only answers based on factual data, the retrieved Wikipedia text is injected directly into a LangChain Prompt Template before being sent to the Gemini API.

## 🧠 Methodology & Approach
* **Architecture Selection:** We utilized a LangChain pipeline to seamlessly connect the user interface, the Wikipedia retriever, and the Google Gemini API.
* **LLM Integration:** The project utilizes `gemini-2.5-flash` (via `ChatGoogleGenerativeAI`) for its high-speed inference and excellent contextual reading comprehension.
* **User Interface:** Instead of a complex web framework, we built a sleek, functional frontend using **Gradio**, allowing for rapid prototyping and easy user interaction.

## 🛠️ Overcoming Technical Challenges
This project required significant troubleshooting and agile problem-solving to achieve a production-ready deployment:

* **Local Environment Limitations:** Initial development on a local macOS terminal resulted in severe package dependency conflicts and environment errors. 
  * *Solution:* Migrated the entire application architecture to the cloud using **Hugging Face Spaces**, creating a clean, isolated container for the app to run perfectly.
* **Model Deprecation & API Failures:** During deployment, the application threw persistent `404 Not Found` errors. Debugging revealed that Google had deprecated the original `gemini-pro` endpoint. 
  * *Solution:* Refactored the LangChain codebase to point to the newer, active `gemini-2.5-flash` model, instantly restoring telemetry and chat functionality.

## 📈 Key Results & Insights
* **Zero Hallucination:** By strictly enforcing the RAG architecture, the chatbot successfully relies on the provided Wikipedia context rather than guessing or fabricating information.
* **Cloud Resilience:** Moving from local development to cloud-based Hugging Face deployment resulted in a much more stable, accessible, and shareable application.

## 📦 App Access & Deployment
To avoid local dependency issues, the entire Gradio application is hosted live on Hugging Face Spaces. You do not need to install anything to test the chatbot.


*Note: The application runs completely in the browser. Just type a topic into the chat box, and it will fetch the relevant Wikipedia context and generate an answer.*

## 🛠️ Tech Stack
* **Language:** Python
* **LLM & APIs:** Google Generative AI (Gemini 2.5 Flash), Wikipedia API
* **Frameworks:** LangChain, Gradio
* **Deployment:** Hugging Face Spaces

## 👩‍💻 Author
**Eshaal Hammad**
* **Email:** eshaalhammad234@gmail.com
