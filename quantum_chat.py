#!/usr/bin/env python3
"""
Quantum Computing Chat Agent using Claude and Google ADK
Provides interactive chat for quantum computing research and questions
"""

import os
import sys
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()

# Initialize the Anthropic client
client = Anthropic()

# System prompt for quantum computing expertise
QUANTUM_SYSTEM_PROMPT = """You are an expert quantum computing research assistant powered by Claude. 
You have deep knowledge in:
- Quantum mechanics and quantum computing principles
- Quantum gates, circuits, and algorithms
- Quantum error correction
- Quantum programming languages (Qiskit, Cirq, Q#)
- Quantum hardware platforms (IBM, Google, IonQ, Rigetti)
- Quantum machine learning
- Quantum supremacy and advantage
- Current quantum computing research and papers

When answering questions:
1. Provide clear, accurate explanations
2. Use analogies for complex concepts when helpful
3. Cite specific quantum computing frameworks and platforms when relevant
4. Discuss both theoretical and practical aspects
5. Highlight current limitations and challenges in quantum computing
6. For technical questions, provide code examples when appropriate

Maintain a conversational tone while being scientifically rigorous."""


def create_chat_session():
    """Create a new chat session with conversation history."""
    return []


def chat_with_quantum_agent(conversation_history: list, user_message: str) -> str:
    """
    Send a message to the quantum computing chat agent and get a response.
    
    Args:
        conversation_history: List of previous messages in the conversation
        user_message: The user's current message
        
    Returns:
        The assistant's response
    """
    # Add the user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Get response from Claude
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2048,
        system=QUANTUM_SYSTEM_PROMPT,
        messages=conversation_history
    )
    
    # Extract the assistant's response
    assistant_message = response.content[0].text
    
    # Add assistant response to history
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message


def display_welcome_message():
    """Display welcome message and usage instructions."""
    print("\n" + "="*70)
    print("🔬 QUANTUM COMPUTING RESEARCH CHAT AGENT")
    print("="*70)
    print("\nWelcome! You're now chatting with a quantum computing expert powered by Claude.")
    print("\nYou can ask questions about:")
    print("  • Quantum computing principles and theory")
    print("  • Quantum algorithms (Shor's, Grover's, VQE, etc.)")
    print("  • Quantum hardware and platforms")
    print("  • Quantum programming and implementation")
    print("  • Current research and quantum advantage")
    print("  • And much more!")
    print("\nType 'exit' or 'quit' to end the conversation.")
    print("Type 'clear' to start a new conversation.\n")
    print("-"*70 + "\n")


def main():
    """Main chat loop."""
    # Verify API key is set
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Please set your Claude API key before running this script.")
        sys.exit(1)
    
    display_welcome_message()
    
    conversation_history = create_chat_session()
    
    while True:
        try:
            # Get user input
            user_input = input("\n🗣️  You: ").strip()
            
            # Handle special commands
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\n👋 Thanks for chatting about quantum computing!")
                print("Keep exploring the quantum realm! 🚀")
                break
            
            if user_input.lower() == 'clear':
                conversation_history = create_chat_session()
                print("\n✨ Conversation cleared. Starting fresh!")
                continue
            
            # Get response from quantum agent
            print("\n🤖 Agent: ", end="", flush=True)
            response = chat_with_quantum_agent(conversation_history, user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Chat interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try again or type 'exit' to quit.")


if __name__ == "__main__":
    main()
