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

The Stanford Question Answering Dataset provides question-answering contexts that can be used for knowledge retrieval and future automated RAG evaluation.

## Retrieval Pipeline

1. Load the selected knowledge source.
2. Extract and clean the text.
3. Split the text into chunks of 800 characters with a 150-character overlap.
4. Convert chunks into vector embeddings.
5. Store embeddings, documents, and metadata in ChromaDB.
6. Convert the user's question into an embedding.
7. Retrieve the most relevant chunks.
8. Display retrieved sources or generate a context-grounded AI answer.

## Performance Optimization

The original indexing implementation processed and inserted individual chunks into ChromaDB.

The optimized implementation uses batch processing to reduce database insertion overhead.

| Metric                        | Before |    After |
| ----------------------------- | -----: | -------: |
| Wikipedia articles            |    100 |      100 |
| Text chunks                   |  5,017 |    5,017 |
| Database insertion calls      |  5,017 |       79 |
| Chunks per database insertion |      1 | Up to 64 |

This represents approximately a 98.4% reduction in database insertion calls. Actual execution-time improvement has not yet been benchmarked.

## Installation

Clone the repository:

```bash
git clone https://github.com/dianavlw/DocuChat.git
cd DocuChat
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
python -m pip install streamlit chromadb python-dotenv openai pypdf sentence-transformers datasets pytest
```

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

Never commit your API key or `.env` file to GitHub.

## Download Wikipedia Dataset

```bash
python scripts/download_wikipedia.py
```

The script uses streaming to download a limited sample of Wikipedia articles rather than the entire dataset.

## Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## Usage

1. Select a knowledge source.
2. Upload a PDF or load an available dataset.
3. Wait for the indexing process to complete.
4. Enter a natural language question.
5. Adjust the number of retrieved chunks.
6. Review the retrieved information and source metadata.
7. Optionally enable AI-generated answers.

## Cost Management

DocuChat supports two retrieval modes:

**Local Retrieval Mode**

- Local embedding generation
- Local vector search
- No OpenAI API requests for retrieval

**AI Generation Mode**

- Retrieved context is provided to GPT-4.1-mini.
- Generates natural language answers.
- May incur OpenAI API charges.

The current application requires an API key at startup, even when local retrieval mode is selected.

## Testing

The project uses pytest for automated testing of document-processing utilities.

Run the test suite:

```bash
python -m pytest -v
```

Additional testing and evaluation goals include:

- Retrieval accuracy
- Chunking correctness
- Source filtering
- Answer faithfulness
- Hallucination detection
- Error handling
- UI automation
- Performance benchmarking

## Current Limitations

- Wikipedia retrieval is limited to the downloaded article sample.
- The current vector database is non-persistent.
- Loading a new knowledge source replaces previously indexed chunks.
- Retrieved information may not always contain the correct answer.
- AI-generated answers require further systematic evaluation.

## Future Improvements

- Persistent ChromaDB storage
- Independent knowledge source indexing
- Automated RAG evaluation using SQuAD
- Retrieval precision and recall metrics
- Hybrid search
- Document reranking
- Improved hallucination detection
- Selenium or Playwright UI automation
- API testing
- CI/CD integration using GitHub Actions
- Embedding model caching
- Retrieval latency monitoring
- Docker deployment

## Author

**Diana Vargas**

Developed as a hands-on project exploring Python, Generative AI, Retrieval-Augmented Generation, semantic search, software testing, and intelligent automation.

GitHub: https://github.com/dianavlw
