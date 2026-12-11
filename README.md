# 📄 DocuChat — AI-Powered Knowledge Assistant

DocuChat is a Python-based Retrieval-Augmented Generation (RAG) application that allows users to explore documents, search knowledge bases, and generate context-grounded AI answers.

The application combines semantic search, local embedding models, vector databases, and large language models through an interactive Streamlit interface.

## Features

- PDF upload and text extraction
- Wikipedia knowledge base integration
- SQuAD dataset integration
- Semantic search using vector embeddings
- Adjustable Top-K retrieval from 1 to 10 chunks
- Source metadata filtering
- Optional AI-generated answers
- Free local retrieval without OpenAI API calls
- Batch embedding processing
- Indexing progress indicators
- Source and chunk transparency

## Technology Stack

| Technology            | Purpose                       |
| --------------------- | ----------------------------- |
| Python                | Application development       |
| Streamlit             | Interactive user interface    |
| ChromaDB              | Vector database               |
| Sentence Transformers | Local embedding generation    |
| all-MiniLM-L6-v2      | Embedding model               |
| GPT-4.1-mini          | AI answer generation          |
| OpenAI API            | LLM integration               |
| PyPDF                 | PDF text extraction           |
| Hugging Face Datasets | Knowledge dataset acquisition |
| pytest                | Automated testing             |
| Git and GitHub        | Version control               |

## RAG Architecture

```text
PDF Upload / Wikipedia / SQuAD
              |
              v
      Text Extraction
              |
              v
       Text Cleaning
              |
              v
         Chunking
              |
              v
      Local Embeddings
              |
              v
          ChromaDB
              |
              v
       Semantic Search
              |
              v
      Top-K Retrieval
              |
       +------+------+
       |             |
       v             v
 Local Results   GPT-4.1-mini
                     |
                     v
              Generated Answer
```

## Knowledge Sources

### PDF Upload

Users can upload PDF documents, extract readable text, and retrieve relevant information using natural language questions.

### Wikipedia

The application uses a locally downloaded sample of 100 English Wikipedia articles as an external knowledge base.

The initial Wikipedia indexing run successfully processed 5,017 text chunks.

### SQuAD

The Stanford Question Answering Dataset provides question-answering contexts that can be used for knowledge retrieval and future automated
