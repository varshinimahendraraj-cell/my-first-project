# Retrieval-Augmented Generation (RAG) – Python Project

## 📌 Project Description
This project demonstrates **Retrieval-Augmented Generation (RAG)** using Python and Large Language Models (LLMs).

It compares responses generated without retrieval and responses generated using retrieved policy documents. The project focuses on improving answer accuracy through relevant information retrieval and grounded responses.

## 🎯 Objectives
- Understand the working of RAG.
- Compare responses with and without RAG.
- Perform document chunking.
- Compare keyword-based and vector-based retrieval.
- Understand the effect of TOP_K values.
- Generate answers using relevant policy information.

## 🛠️ Technologies Used
- Python
- PyTorch
- Hugging Face Transformers
- Sentence Transformers
- Qwen 2.5 Instruct
- MiniLM (all-MiniLM-L6-v2)
- Jupyter Notebook / Kaggle Notebook

## ⚙️ Project Modules

1. **LLM Loading:** Loads the Qwen 2.5 language model.
2. **No-RAG Response:** Generates answers without external policy information.
3. **Document Chunking:** Divides policy documents into meaningful sections.
4. **Keyword Retrieval:** Retrieves relevant policies using keyword matching.
5. **Vector Retrieval:** Uses MiniLM embeddings and cosine similarity.
6. **Grounded Generation:** Generates answers using retrieved policy information.
7. **TOP_K Comparison:** Compares retrieval results for different TOP_K values.

## 📂 Project Structure

```text
RAG-Project/
│
├── sessions-3-rag.ipynb
└── README.md
```

## ▶️ How to Run

1. Download or clone this repository.
2. Open `sessions-3-rag.ipynb` in Jupyter Notebook or Kaggle.
3. Enable internet access if model weights are not cached.
4. Select GPU if available.
5. Run all cells in order.
6. Observe the generated answers and retrieval results.

## 📊 Expected Outcome

- Understand the difference between RAG and No-RAG.
- Compare keyword and vector retrieval.
- Retrieve relevant policy documents.
- Generate answers grounded in retrieved information.
- Analyze the impact of different TOP_K values.

## 📚 Conclusion

This project demonstrates how Retrieval-Augmented Generation improves the process of answering questions by retrieving relevant information from documents before generating responses. It also highlights the importance of proper document chunking, retrieval accuracy and context selection.


Computer Science and Engineering

Government College of Engineering, Erode
