# 🚀 Prompt Router

An intelligent LLM-powered routing system that classifies user intents and dispatches them to specialized AI personas. Each prompt is analyzed and routed to the most appropriate response handler based on your needs.

## Features

✨ **Intelligent Intent Classification** - Automatically detects whether your request is about coding, data analysis, writing, career advice, or something else  
🎯 **Specialized Personas** - Each category has a tailored system prompt optimized for quality responses  
🏷️ **Manual Override Support** - Use `@code`, `@data`, `@writing`, or `@career` prefixes to force a specific category  
📊 **Comprehensive Logging** - All interactions are logged to `logs/route_log.jsonl` for analysis and debugging  
⚡ **Interactive & CLI Modes** - Run interactively or pass messages from the command line  
🔧 **Built on Groq's LLaMA 3.3** - Uses fast, reliable inference via Groq's API  

## Intent Categories

The router supports five intent categories:

| Category | Purpose | Use When | Example |
|----------|---------|----------|---------|
| **code** | Programming assistance | You need code, debugging help, or architecture guidance | "How do I parse JSON in Python?" |
| **data** | Data analysis & statistics | You need help interpreting datasets or creating visualizations | "What visualization would show correlation?" |
| **writing** | Writing improvement | You want feedback on clarity, tone, and structure | "Review my email for tone" |
| **career** | Career guidance | You need actionable career advice | "Should I learn Docker?" |
| **unclear** | Fallback handler | Your intent doesn't fit above categories | Anything ambiguous |

## Installation

### Prerequisites
- Python 3.8+
- Groq API key (get one free at [console.groq.com](https://console.groq.com))

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd prompt-router
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**
   Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

### Interactive Mode
Start the interactive prompt:
```bash
python main.py
```

Then type your messages. The system will classify intent, route appropriately, and log the interaction:
```
🚀 Prompt Router Ready. Type 'quit' to exit.

You: How do I reverse a list in Python?
📨 User: How do I reverse a list in Python?
🔍 Detected Intent: code (confidence: 0.95)
🤖 Response:
[Expert code response here]
📝 Logged to route_log.jsonl
```

### Command Line Mode
Pass messages directly as arguments:
```bash
python main.py "How do I improve my resume?"
```

### Manual Category Override
Force a specific category using the `@` prefix:
```bash
You: @code explain what APIs are
You: @writing review my cover letter
You: @data analyze this trend
```

## Project Structure

```
prompt-router/
├── main.py                 # Entry point (interactive & CLI modes)
├── requirements.txt        # Python dependencies
├── .env                    # API key (create this)
├── Dockerfile              # Container configuration
├── config/
│   └── prompts.json        # System prompts for each category
├── src/
│   ├── classifier.py       # Intent classification logic
│   ├── router.py           # Routing & response generation
│   └── logger.py           # Logging functionality
└── tests/
    ├── test_classifier.py  # Classifier tests
    ├── test_messages.py    # Integration tests
    └── test_router.py      # Router tests
```

## How It Works

1. **Classification** - Your message is sent to Groq's LLaMA model with a classifier prompt
2. **Intent Extraction** - The classifier returns a JSON with `intent` label and `confidence` score
3. **Override Check** - If your message starts with `@category`, that category is used instead
4. **Confidence Threshold** - If confidence < 70%, the message is routed to "unclear" handler
5. **Prompt Selection** - The appropriate system prompt is loaded from `config/prompts.json`
6. **Response Generation** - Your message + system prompt are sent to LLaMA for a specialized response
7. **Logging** - Message, intent, and response are logged to `logs/route_log.jsonl`

## Testing

Run the test suite:
```bash
pytest tests/
```

Run specific test file:
```bash
python tests/test_messages.py
```

## Configuration

### System Prompts
Edit `config/prompts.json` to customize the AI personas for each category. Each category has:
- **code** - Production-quality code with error handling
- **data** - Statistical analysis with visualization suggestions
- **writing** - Feedback-focused coaching (no rewriting)
- **career** - Actionable advice with clarifying questions
- **unclear** - Friendly fallback that asks for clarification

### Confidence Threshold
Modify `CONFIDENCE_THRESHOLD` in `src/router.py` (default: 0.7) to adjust when the router falls back to "unclear"

## Logs

All interactions are saved to `logs/route_log.jsonl` as newline-delimited JSON:
```json
{"message": "...", "intent": "...", "confidence": 0.95, "response": "...", "timestamp": "..."}
```

## Docker

Build and run with Docker:
```bash
docker build -t prompt-router .
docker run --env GROQ_API_KEY=your_key prompt-router
```

## Requirements

- `openai>=1.0.0` - LLM client library
- `python-dotenv>=1.0.0` - Environment variable management
- `pytest>=7.0.0` - Testing framework
- `flask>=3.0.0` - Web framework (optional, for future API)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "GROQ_API_KEY not found" | Make sure `.env` file exists in repo root with your API key |
| "No module named groq" | Run `pip install -r requirements.txt` again |
| Low confidence routing | The message is ambiguous; try being more specific or use `@category` |
| Empty logs | Check file permissions in `logs/` directory |

## Future Enhancements

- [ ] REST API endpoint for routing
- [ ] Custom persona creation UI
- [ ] Dashboard for log visualization
- [ ] Multi-language support
- [ ] Response caching for common queries
1. User sends a message
2. Classifier LLM detects intent (code/data/writing/career/unclear)
3. Router selects the matching expert persona
4. Expert LLM generates a high-quality response
5. Everything is logged to route_log.jsonl
