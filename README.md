# QuantumResearchGoogleADK

An intelligent chat agent powered by Claude AI and Google ADK to help research and answer questions about quantum computing execution and research.

## 🚀 Features

- **Interactive Chat Interface**: Talk directly with a quantum computing expert
- **Claude AI Integration**: Leverages Claude's latest model for accurate, detailed responses
- **Conversation History**: Maintains context throughout your chat session
- **Quantum Computing Expertise**: Covers quantum algorithms, hardware, programming, and more
- **Research-Focused**: Designed for quantum computing research and education

## 📋 Prerequisites

- Python 3.8+
- An Anthropic API key (get it from [console.anthropic.com](https://console.anthropic.com))

## 🔧 Installation & Setup

### 1. Clone or navigate to the repository
```bash
cd /workspaces/QuantumResearchGoogleADK
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up your API key
Create a `.env` file in the project root (copy from `.env.example`):
```bash
cp .env.example .env
```

Then edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your-actual-api-key-here
```

Alternatively, set the environment variable directly:
```bash
export ANTHROPIC_API_KEY=your-api-key-here
```

## 💬 Usage

Run the chat agent:
```bash
python quantum_chat.py
```

Once started, you can:
- **Ask questions** about quantum computing topics
- **Type 'clear'** to start a new conversation
- **Type 'exit' or 'quit'** to end the chat

### Example Questions

- "What is quantum entanglement and why is it important?"
- "Explain Shor's algorithm and its implications"
- "How does quantum error correction work?"
- "What are the differences between IBM Qiskit and Google Cirq?"
- "Tell me about quantum supremacy"

## 📚 What You Can Ask About

- **Quantum Mechanics**: Qubits, superposition, entanglement, measurement
- **Quantum Algorithms**: Shor's, Grover's, VQE, QAOA, quantum simulation
- **Quantum Hardware**: IBM, Google, IonQ, Rigetti platforms
- **Quantum Programming**: Qiskit, Cirq, Q#, PyQuil
- **Quantum Machine Learning**: Variational algorithms, quantum neural networks
- **Current Research**: Quantum advantage, error correction, scalability
- **Practical Implementation**: Circuit design, optimization, debugging

## 🔄 Conversation Features

- **Context Awareness**: The agent remembers your conversation history
- **Follow-up Questions**: Ask clarifying questions naturally
- **Code Examples**: Get practical code examples when discussing implementation
- **Deep Dives**: Explore topics in as much depth as you want

## 📝 Project Structure

```
QuantumResearchGoogleADK/
├── quantum_chat.py       # Main chat application
├── requirements.txt      # Python dependencies
├── .env.example         # Example environment configuration
└── README.md            # This file
```

## 🛠️ Requirements

- anthropic >= 0.7.0
- python-dotenv >= 1.0.0

## 📝 License

This project is part of the QuantumResearchGoogleADK initiative.

## 🤝 Support

For issues or questions about using this chat agent, check out:
- [Anthropic Documentation](https://docs.anthropic.com)
- [Quantum Computing Resources](https://quantum.ibm.com/)

---

**Happy quantum computing exploration!** 🚀
