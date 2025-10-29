# RAG Preview

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A modern Retrieval-Augmented Generation (RAG) system built with Python, designed to provide intelligent Q&A responses based on a curated knowledge base. This project leverages OpenAI's embeddings for semantic search and integrates with local vLLM servers for efficient language model inference.

## 🚀 Features

- **Semantic Search**: Utilizes OpenAI's text-embedding-3-small model for high-accuracy question matching
- **Local LLM Integration**: Seamlessly connects to vLLM servers for fast, local inference
- **Extensible Knowledge Base**: Easy-to-update JSON-based data structure for QA pairs
- **Conversational AI**: Friendly, context-aware responses with fallback to general knowledge
- **Modular Architecture**: Clean separation of retrieval and generation components
- **Environment-Based Configuration**: Secure API key management with python-dotenv

## 📋 Prerequisites

- Python 3.10 or higher
- OpenAI API key (for embeddings)
- vLLM server running locally (for chat completions)
- Git (for cloning the repository)

## 🛠 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/rag-preview.git
   cd rag-preview
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or if using the project structure:
   ```bash
   pip install .
   ```

## ⚙️ Configuration

1. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

2. **Start your vLLM server:**
   Ensure you have a vLLM server running locally. For example:
   ```bash
   python -m vllm.entrypoints.openai.api_server \
     --model unsloth/Qwen3-1.7B-unsloth-bnb-4bit \
     --host 0.0.0.0 \
     --port 8000
   ```

## 🎯 Usage

### Running the Q&A Bot

1. Activate your virtual environment:
   ```bash
   source venv/bin/activate
   ```

2. Run the main application:
   ```bash
   python main.py
   ```

3. Interact with the bot:
   ```
   Welcome to the Q&A bot. Type 'exit' to quit.

   You: What undergraduate degrees are available at the Sri Lanka IIT campus?
   Bot: The Informatics Institute of Technology (IIT) in Sri Lanka, in collaboration with the University of Westminster (UK), offers undergraduate degrees in Software Engineering, Computer Science, Business Information Systems, and Business Management.

   You: exit
   ```

### Using the RAG Module Directly

```python
from src.RAG.rag import RAG

rag = RAG()
answer = rag.get_best_answer("What is the industry placement program at IIT Sri Lanka?")
print(answer)
```

## 📁 Project Structure

```
rag-preview/
├── main.py                 # Main application entry point
├── pyproject.toml          # Project configuration and dependencies
├── README.md               # This file
├── requirements.txt        # Python dependencies (if not using pyproject.toml)
├── .env                    # Environment variables (create this file)
└── src/
    └── RAG/
        ├── rag.py          # Core RAG implementation
        ├── __pycache__/    # Python cache files
        └── data/
            └── data.json   # Knowledge base with QA pairs
```

## 🔧 Customization

### Adding New Knowledge

Edit `src/RAG/data/data.json` to add more QA pairs:

```json
{
    "qa_pairs": [
        {
            "question": "Your new question here?",
            "answer": "Your detailed answer here."
        }
    ]
}
```

### Changing the Embedding Model

Modify the model in `src/RAG/rag.py`:

```python
response = self.client.embeddings.create(
    input=texts,
    model="text-embedding-ada-002"  # Change to your preferred model
)
```

### Adjusting Similarity Threshold

Currently uses the best match. For more advanced filtering, modify `get_best_answer` method.

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -e .[dev]

# Run tests
python -m pytest

# Format code
black src/
isort src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for providing powerful embedding and language models
- vLLM for efficient local LLM serving
- The Python community for excellent libraries

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/rag-preview/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

---

*Built with ❤️ using Python and modern AI technologies*