# Quick Start Guide

Get the Quantum Computing Chat Agent running in 3 simple steps!

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Set Up Your API Key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Anthropic API key
nano .env
# OR set it directly
export ANTHROPIC_API_KEY=sk-ant-...your-key...
```

Get your API key from: https://console.anthropic.com

## Step 3: Run the Chat
```bash
python quantum_chat.py
```

## Example Conversation

```
🗣️  You: What is a quantum gate?

🤖 Agent: A quantum gate is the quantum computing equivalent of a classical logic gate. 
It's a fundamental operation that manipulates qubits...

🗣️  You: Can you give me a code example?

🤖 Agent: Sure! Here's how to create a simple quantum circuit using Qiskit:
[code example follows]
```

## Commands

| Command | Action |
|---------|--------|
| `exit` or `quit` | End the chat |
| `clear` | Start a new conversation |
| Any question | Ask the quantum expert |

## Tips

- 💡 Be specific about what you want to know
- 🔄 Follow up with related questions to dive deeper
- 📚 Ask for code examples if discussing implementation
- 🤔 Request explanations for complex concepts

## Troubleshooting

**Error: "ANTHROPIC_API_KEY not set"**
- Make sure you've created a `.env` file with your API key
- Or set the environment variable: `export ANTHROPIC_API_KEY=your-key`

**No response or slow response**
- Check your internet connection
- Verify your API key is valid at https://console.anthropic.com

**Module not found errors**
- Run `pip install -r requirements.txt` again
- Make sure you're using Python 3.8 or higher

## Next Steps

- Explore quantum algorithms in depth
- Ask about quantum hardware platforms
- Get code examples for quantum programming
- Discuss cutting-edge quantum research

Enjoy exploring quantum computing! 🚀
