# Justice Bot - AI-Powered Legal Advisor

![Project Banner](https://placehold.co/1200x400/000080/FFFFFF/png?text=Justice+Bot\nAI+Legal+Advisor)

A sophisticated legal information retrieval system that uses a Retrieval-Augmented Generation (RAG) model to provide users with preliminary legal information based on a corpus of legal documents.

---

## 📜 Description

Justice Bot is a proof-of-concept project designed to make legal information more accessible. It leverages the power of Large Language Models (LLMs) combined with a vector database to answer user queries. Instead of just relying on the LLM's pre-trained knowledge, it first retrieves relevant sections from a specialized legal document corpus and then uses that context to generate a precise and contextually-aware answer.

This project was developed to explore the practical applications of RAG architecture in specialized domains like law, where accuracy and source-based information are critical.

---

## ✨ Features

* **Context-Aware Responses**: Provides answers based on a specific legal document corpus, reducing inaccuracies.
* **Vector Search**: Uses FAISS for efficient and fast retrieval of relevant document chunks.
* **LLM Integration**: Seamlessly integrates with Large Language Models to synthesize information.
* **Modular Architecture**: Built with Python and LangChain for easy extension and maintenance.
* **Simple User Interface**: A straightforward command-line interface for asking legal questions.

---

## 🛠️ Tech Stack

* **Backend**: Python
* **AI/ML Frameworks**: LangChain, PyTorch
* **Vector Database**: FAISS (Facebook AI Similarity Search)
* **Core Libraries**: Pandas, NumPy, Scikit-learn
* **Environment Management**: Docker (Optional)



[Image of a Retrieval-Augmented Generation (RAG) architecture diagram]


---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

* Python 3.9+
* pip (Python package installer)
* A Large Language Model API Key (e.g., from OpenAI or Hugging Face)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/RAG-Legal-Advisor.git](https://github.com/your-username/RAG-Legal-Advisor.git)
    cd RAG-Legal-Advisor
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    * Create a file named `.env` in the root directory.
    * Add your LLM API key to this file:
        ```
        API_KEY="your_api_key_here"
        ```

### Running the Application

1.  **Prepare your data:**
    * Place your legal documents (e.g., in `.txt` or `.pdf` format) inside the `/corpus` directory.
    * Run the ingestion script to process the documents and create the vector store.
        ```bash
        python ingest.py
        ```
        *This only needs to be done once, or whenever you update the documents in the corpus.*

2.  **Start the application:**
    ```bash
    python app.py
    ```

3.  **Ask a question:**
    * The application will prompt you to enter your legal query. Type your question and press Enter to receive an answer.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

---

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.
