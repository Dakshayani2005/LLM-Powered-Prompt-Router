from src.classifier import classify_intent
from src.router import route_and_respond
from src.logger import log_route

def run(message: str):
    print(f"\n📨 User: {message}")
    
    intent = classify_intent(message)
    print(f"🔍 Detected Intent: {intent['intent']} (confidence: {intent['confidence']:.2f})")
    
    response = route_and_respond(message, intent)
    print(f"\n🤖 Response:\n{response}")
    
    log_route(message, intent, response)
    print(f"\n📝 Logged to route_log.jsonl")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        # Run with a single message from command line
        run(" ".join(sys.argv[1:]))
    else:
        # Interactive loop
        print("🚀 Prompt Router Ready. Type 'quit' to exit.\n")
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() in ("quit", "exit"):
                break
            if user_input:
                run(user_input)