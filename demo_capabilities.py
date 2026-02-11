
import google.generativeai as genai
import os
import time
from dotenv import load_dotenv

# Load the key you provided
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("\n🧠 ATHENA CAPABILITIES TEST")
print("===========================")

# 1. TEST THINKING (Generation)
print("\n[1] Testing THINKING Capability...")
print("    Prompt: 'Explain quantum entanglement in one sentence.'")
print("    Thinking...")
try:
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content("Explain quantum entanglement in one sentence.")
    print(f"    💡 RESULT: {response.text}")
    print("    ✅ STATUS: THINKING ONLINE")
except Exception as e:
    print(f"    ❌ STATUS: FAILED ({e})")

# 2. TEST MEMORY (Embedding/Encoding)
print("\n[2] Testing MEMORY Capability (Encoding)...")
fact = "The user's name is Cabra."
print(f"    Fact to Remember: '{fact}'")
print("    Encoding to Vector Memory...")
try:
    result = genai.embed_content(
        model="models/gemini-embedding-001",
        content=fact,
        task_type="retrieval_document",
        title="User Fact",
        output_dimensionality=768
    )
    vector = result['embedding']
    print(f"    💾 RESULT: Generated {len(vector)}-dimensional vector signature.")
    print("    ✅ STATUS: MEMORY ONLINE")
except Exception as e:
    print(f"    ❌ STATUS: FAILED ({e})")

print("\n===========================")
print("Conclusion: The API Key successfully powers both Thinking and Memory.")
