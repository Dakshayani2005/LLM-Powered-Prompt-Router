import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.classifier import classify_intent
from src.router import route_and_respond
from src.logger import log_route

TEST_MESSAGES = [
    "how do i sort a list of objects in python?",
    "explain this sql query for me",
    "This paragraph sounds awkward, can you help me fix it?",
    "I'm preparing for a job interview, any tips?",
    "what's the average of these numbers: 12, 45, 23, 67, 34",
    "Help me make this better.",
    "I need to write a function that takes a user id and returns their profile, but also i need help with my resume.",
    "hey",
    "Can you write me a poem about clouds?",
    "Rewrite this sentence to be more professional.",
    "I'm not sure what to do with my career.",
    "what is a pivot table",
    "fxi thsi bug pls: for i in range(10) print(i)",
    "How do I structure a cover letter?",
    "My boss says my writing is too verbose."
]

def test_all_messages():
    for msg in TEST_MESSAGES:
        intent = classify_intent(msg)
        response = route_and_respond(msg, intent)
        log_route(msg, intent, response)
        print(f"\n✅ [{intent['intent']} | {intent['confidence']:.2f}] {msg[:50]}...")
        assert "intent" in intent
        assert "confidence" in intent
        assert isinstance(response, str) and len(response) > 0

if __name__ == "__main__":
    test_all_messages()