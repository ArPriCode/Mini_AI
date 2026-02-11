"""
Context Retrieval System for Socratic Study Buddy
Implements keyword-based text retrieval from the knowledge base.
"""

def load_knowledge_base(filepath="knowledge_base.txt"):
    """
    Load the knowledge base from a text file.
    
    Args:
        filepath: Path to the knowledge base text file
        
    Returns:
        dict: Dictionary mapping section names to their content
    """
    sections = {}
    current_section = None
    current_content = []
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.rstrip('\n')
                
                # Check if this is a section header
                if line.startswith("SECTION:"):
                    # Save previous section if exists
                    if current_section:
                        sections[current_section] = '\n'.join(current_content)
                    
                    # Start new section
                    current_section = line.replace("SECTION:", "").strip()
                    current_content = []
                elif line.startswith("---") or line.startswith("==="):
                    # Skip separator lines
                    continue
                else:
                    current_content.append(line)
            
            # Save the last section
            if current_section:
                sections[current_section] = '\n'.join(current_content)
                
    except FileNotFoundError:
        print(f"Error: Could not find {filepath}")
        return {}
    
    return sections


def retrieve_context(question, knowledge_base):
    """
    Retrieve relevant context sections based on the question.
    Uses simple keyword matching to find appropriate sections.
    
    Args:
        question: The user's question (string)
        knowledge_base: Dictionary of sections from load_knowledge_base()
        
    Returns:
        str: Concatenated relevant sections
    """
    question_lower = question.lower()
    
    # Define keyword mappings to sections
    keyword_mappings = {
        "Newton's First Law of Motion": ["first law", "inertia", "rest", "motion stays"],
        "Newton's Second Law of Motion": ["second law", "f = ma", "force mass acceleration", "f=ma"],
        "Newton's Third Law of Motion": ["third law", "action reaction", "equal opposite"],
        "Law of Universal Gravitation": ["gravity", "gravitation", "gravitational", "universal gravitation", "planets", "orbit"],
        "Force and Acceleration": ["force", "acceleration", "net force", "types of force"],
        "Mass vs Weight": ["mass", "weight", "difference between"]
    }
    
    # Find matching sections
    relevant_sections = []
    for section_name, keywords in keyword_mappings.items():
        for keyword in keywords:
            if keyword in question_lower:
                if section_name in knowledge_base:
                    relevant_sections.append((section_name, knowledge_base[section_name]))
                break
    
    # If no specific match, return a general overview
    if not relevant_sections:
        # Return first few sections as general context
        general_sections = list(knowledge_base.items())[:2]
        relevant_sections = general_sections
    
    # Format the response
    context = ""
    for section_name, content in relevant_sections:
        context += f"\n=== {section_name} ===\n{content}\n"
    
    return context.strip()


def test_retrieval():
    """
    Test the retrieval system with a hardcoded question.
    This is the Phase 1 milestone check.
    """
    print("=" * 60)
    print("PHASE 1 MILESTONE CHECK: Context Retrieval Test")
    print("=" * 60)
    
    # Load knowledge base
    print("\n[1] Loading knowledge base...")
    kb = load_knowledge_base()
    print(f"✓ Loaded {len(kb)} sections")
    
    # Test question
    test_question = "What is the formula for gravity?"
    print(f"\n[2] Test Question: '{test_question}'")
    
    # Retrieve context
    print("\n[3] Retrieved Context:")
    print("-" * 60)
    context = retrieve_context(test_question, kb)
    print(context)
    print("-" * 60)
    
    # Verify it contains the answer
    print("\n[4] Verification:")
    if "F = G × (m₁ × m₂) / r²" in context or "F = G" in context:
        print("✅ SUCCESS: Retrieved text contains the gravity formula")
    else:
        print("❌ FAIL: Retrieved text does NOT contain the gravity formula")
    
    print("\n" + "=" * 60)
    print("END OF MILESTONE CHECK")
    print("=" * 60)


if __name__ == "__main__":
    test_retrieval()
