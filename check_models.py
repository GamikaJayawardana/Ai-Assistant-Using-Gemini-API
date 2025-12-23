from google import genai

# Ask for the key securely
api_key = input("Paste your NEW API Key: ")

try:
    client = genai.Client(api_key=api_key.strip())

    print("\n✅ Connection Successful! Here are your available models:\n")

    # Simple loop that just prints names
    for m in client.models.list():
        print(f"Model ID: {m.name}")

except Exception as e:
    print(f"\n❌ Error: {e}")
