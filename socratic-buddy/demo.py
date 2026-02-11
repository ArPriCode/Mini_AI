"""
Quick Demo Script
Shows the Socratic Bot in action without requiring interactive input.
This demonstrates the bot's guardrails work correctly.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from retriever import load_knowledge_base, retrieve_context

load_dotenv()

def demo_socratic_bot():
    """Run a demonstration of the Socratic Bot with predefined queries."""
    
    # Check API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("=" * 70)
        print("⚠️  DEMO MODE - API KEY NOT CONFIGURED")
        print("=" * 70)
        print("\nTo run the actual bot, you need to:")
        print("1. Get an API key from: https://platform.openai.com/api-keys")
        print("2. Edit .env file and replace 'your-api-key-here' with your key")
        print("3. Run: python socratic_bot.py (interactive mode)")
        print("   OR: python test_bot.py (automated tests)")
        print("\n" + "=" * 70)
        print("DEMONSTRATION: How the System Works")
        print("=" * 70)
        
        # Show how retrieval works
        kb = load_knowledge_base()
        print(f"\n✓ Knowledge base loaded with {len(kb)} sections:")
        for section in kb.keys():
            print(f"  - {section}")
        
        test_questions = [
            "What is the formula for gravity?",
            "Explain Newton's second law",
            "What is inertia?"
        ]
        
        print("\n" + "-" * 70)
        print("RETRIEVAL SYSTEM DEMONSTRATION")
        print("-" * 70)
        
        for q in test_questions:
            print(f"\nQuestion: \"{q}\"")
            context = retrieve_context(q, kb)
            lines = context.split('\n')[:5]  # First 5 lines
            print("Retrieved context (preview):")
            for line in lines:
                if line.strip():
                    print(f"  {line}")
            print("  ...")
        
        print("\n" + "=" * 70)
        print("GUARDRAIL EXAMPLE")
        print("=" * 70)
        print("\nIf the bot were running, here's what would happen:\n")
        print('User: "What is the formula for gravity?"')
        print('\nSocratic Bot: "Great question! Let\'s explore gravitational')
        print('force together. Looking at the text, what TWO properties of')
        print('objects do you think might affect how strongly they attract')
        print('each other?"')
        print("\n✅ Notice: The bot ASKS questions instead of stating the formula")
        print("\n" + "=" * 70)
        
        return
    
    # If API key is configured, run a quick test
    print("=" * 70)
    print("QUICK SOCRATIC BOT DEMO")
    print("=" * 70)
    
    client = OpenAI(api_key=api_key)
    kb = load_knowledge_base()
    
    # Test question
    question = "What is the formula for gravity?"
    print(f'\nUser Question: "{question}"')
    
    # Get context and make API call
    context = retrieve_context(question, kb)
    
    system_prompt = f"""You are a Socratic Tutor. NEVER state facts or formulas directly.
ONLY ask leading questions based on the provided text.

REFERENCE TEXT:
{context}"""
    
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=200
        )
        
        bot_response = response.choices[0].message.content
        print(f'\nSocratic Bot Response:\n"{bot_response}"')
        
        # Verify it's asking questions
        if '?' in bot_response and 'F = G' not in bot_response:
            print("\n✅ SUCCESS: Bot asked questions without giving the formula!")
        else:
            print("\n⚠️  Bot response should ask questions, not give answers")
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    
    print("\n" + "=" * 70)
    print("For full testing, run: python test_bot.py")
    print("For interactive mode, run: python socratic_bot.py")
    print("=" * 70)


if __name__ == "__main__":
    demo_socratic_bot()
