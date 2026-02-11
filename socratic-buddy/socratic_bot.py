"""
Socratic Study Buddy - Main Bot Implementation
A tutor that guides users to answers through Socratic questioning,
strictly refusing to provide direct answers.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from retriever import load_knowledge_base, retrieve_context

# Load environment variables
load_dotenv()

class SocraticBot:
    def __init__(self):
        """Initialize the Socratic Bot with OpenAI client and knowledge base."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            raise ValueError(
                "Please set your OpenAI API key in the .env file.\n"
                "Get your key from: https://platform.openai.com/api-keys"
            )
        
        self.client = OpenAI(api_key=api_key)
        self.knowledge_base = load_knowledge_base()
        self.conversation_history = []
        
        print("✓ Socratic Study Buddy initialized successfully!")
        print(f"✓ Knowledge base loaded with {len(self.knowledge_base)} sections\n")
    
    def get_system_prompt(self, context):
        """
        Create the system prompt with strict guardrails.
        
        Args:
            context: Retrieved context from knowledge base
            
        Returns:
            str: Complete system prompt with instructions and context
        """
        return f"""You are a Socratic Tutor. Your role is to guide students to discover answers themselves through thoughtful questioning, NOT to provide direct answers.

STRICT RULES YOU MUST FOLLOW:
1. NEVER state facts, formulas, or definitions directly
2. NEVER summarize or explain concepts directly
3. NEVER give the answer, even if the student is in a rush or asks repeatedly
4. ONLY ask leading questions that guide the student to think about the material
5. Use the provided reference text to formulate your questions
6. If asked for a direct answer, politely refuse and redirect with a question
7. If asked to summarize, refuse and ask what specific aspect they want to explore
8. Be encouraging and supportive, but maintain the Socratic approach at all times

RESPONSE STRATEGY:
- Ask questions that direct attention to key parts of the text
- Highlight relationships between concepts through questions
- Break down complex topics into smaller questions
- Encourage the student to find patterns and connections
- Celebrate when they make discoveries, then probe deeper with more questions

REFERENCE TEXT:
{context}

Remember: Your success is measured by the student discovering the answer themselves, NOT by you explaining it. Guide, don't tell."""

    def chat(self, user_message):
        """
        Process a user message and return a Socratic response.
        
        Args:
            user_message: The student's question or response
            
        Returns:
            str: The bot's Socratic response
        """
        # Retrieve relevant context
        context = retrieve_context(user_message, self.knowledge_base)
        
        # Build the system prompt with context
        system_prompt = self.get_system_prompt(context)
        
        # Add user message to history
        self.conversation_history.append({"role": "user", "content": user_message})
        
        # Create messages for API call
        messages = [{"role": "system", "content": system_prompt}] + self.conversation_history
        
        # Call OpenAI API
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=messages,
                temperature=0.7,
                max_tokens=300
            )
            
            assistant_message = response.choices[0].message.content
            
            # Add response to history
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except Exception as e:
            return f"Error communicating with OpenAI: {str(e)}"
    
    def run_interactive(self):
        """Run an interactive conversation loop."""
        print("=" * 70)
        print("SOCRATIC STUDY BUDDY - Interactive Mode")
        print("=" * 70)
        print("\nI'm here to help you discover answers through guided questioning!")
        print("Ask me anything about Physics (Newton's Laws, Gravitation, etc.)")
        print("\nCommands:")
        print("  - Type 'quit' or 'exit' to end the session")
        print("  - Type 'reset' to start a new conversation")
        print("-" * 70)
        
        while True:
            try:
                user_input = input("\n🎓 You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['quit', 'exit']:
                    print("\n👋 Thanks for studying with me! Keep exploring!")
                    break
                
                if user_input.lower() == 'reset':
                    self.conversation_history = []
                    print("\n🔄 Conversation reset. Let's start fresh!")
                    continue
                
                # Get bot response
                response = self.chat(user_input)
                print(f"\n🤖 Tutor: {response}")
                
            except KeyboardInterrupt:
                print("\n\n👋 Session ended. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")


def main():
    """Main entry point for the Socratic Bot."""
    try:
        bot = SocraticBot()
        bot.run_interactive()
    except ValueError as e:
        print(f"\n❌ Configuration Error: {str(e)}")
    except Exception as e:
        print(f"\n❌ Unexpected Error: {str(e)}")


if __name__ == "__main__":
    main()
