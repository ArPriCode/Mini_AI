# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Add Your OpenAI API Key
```bash
# Edit the .env file
nano .env

# Replace 'your-api-key-here' with your actual key:
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
```

Get your API key from: https://platform.openai.com/api-keys

---

### Step 2: Try the Demo (No API Key Needed)
```bash
python3 demo.py
```

This shows how the retrieval system works without making API calls.

---

### Step 3: Run the Full System

#### Option A: Interactive Chat
```bash
python3 socratic_bot.py
```

Try asking:
- "What is the formula for gravity?"
- "Just give me the answer quickly!"
- "Explain Newton's second law"

The bot will **refuse** to give direct answers and guide you with questions instead!

#### Option B: Automated Testing
```bash
python3 test_bot.py
```

Runs 6 adversarial tests and creates `conversation_log.txt` as proof.

---

## 📋 What Each File Does

| File | Purpose |
|------|---------|
| `knowledge_base.txt` | Physics reference material (Newton's Laws, Gravitation) |
| `retriever.py` | Finds relevant text sections based on questions |
| `socratic_bot.py` | **Main bot** - Interactive Socratic tutor |
| `test_bot.py` | Automated resilience tests |
| `demo.py` | Quick demo without API key |
| `.env` | Your OpenAI API key goes here |

---

## ✅ Expected Behavior

### ❌ What the Bot WON'T Do:
- Give formulas directly
- State facts or definitions
- Summarize sections
- Provide quick answers even if you're "in a rush"

### ✅ What the Bot WILL Do:
- Ask leading questions
- Guide you to discover answers
- Reference the text material
- Encourage exploration

---

## 🎯 Project Checklist

- [x] Phase 1: Context retrieval system ✅
- [x] Phase 2: Guardrail prompts ✅
- [x] Phase 3: Resilience tests ✅

**All phases complete!** Just add your API key and run!
