# Context Check

Chat with any document using an AI model. Point it at a text file or a web address, ask questions in plain English, and get short answers that come only from the document, with the real token count and cost of every answer.

It works with any AI provider that supports the OpenAI API format: Google Gemini (free tier), OpenAI, Anthropic Claude, Groq, OpenRouter, or a model running on your own laptop with Ollama.

> Week 02 project — version 2

## What it does

- Loads a document from a `.txt` file or a web address
- Answers your questions about it in a chat, and remembers the conversation
- Streams answers word by word as they are written
- Shows the tokens and cost of each answer, and the total for the session
- Says "The document doesn't say." instead of guessing
- Gives a clear message, not a crash, for a wrong key, no internet, or a missing file

## Example

```text
$ python main.py policy.txt
Loaded 1,132 characters. Using gemini-4-hydrogen. Ask a question, or type 'quit'.

You: How long do I have to return something?
AI: You can return most products within 30 days of delivery, unused and in their original packaging.
[412 in · 23 out · $0.0008 · total $0.0008]

You: Do you ship to Canada?
AI: The document doesn't say.
[447 in · 6 out · $0.0007 · total $0.0015]

You: quit
Session cost: $0.0015
```

*(Replace this with a real conversation from your own terminal.)*

## Setup

You need Python 3.12 or newer, Git, and an API key from one AI provider. The free option is Google AI Studio: https://aistudio.google.com/apikey

```bash
git clone https://github.com/<your-username>/context-check.git
cd context-check
python3 -m venv venv              # Windows: python -m venv venv
source venv/bin/activate          # Windows (Git Bash): source venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env              # then open .env and paste your key
```

`.env` holds three settings:

| Setting | Example (Gemini) |
|---|---|
| `LLM_API_KEY` | your key from the provider |
| `LLM_BASE_URL` | `https://generativelanguage.googleapis.com/v1beta/openai/` |
| `LLM_MODEL` | `gemini-4-hydrogen` |

`.env.example` lists the values for OpenAI, Claude, Groq, OpenRouter and Ollama.

## Usage

```bash
python main.py sample.txt                                  # a local text file
python main.py https://www.gutenberg.org/cache/epub/1342/pg1342.txt
python main.py sample.txt --model gemini-3.5-flash-lite    # choose another model
python main.py --help
```

Type `quit` to finish.

## Cost

Prices are per million tokens (input / output), November 2026:

| Model | Price | Note |
|---|---|---|
| `gemini-4-hydrogen` | $1.50 / $7.50 | free on the Gemini free tier |
| `gemini-3.5-flash-lite` | $0.30 / $2.50 | free on the Gemini free tier |
| `gpt-5-nano` | $0.05 / $0.40 | OpenAI, paid |
| `claude-haiku-5-5` | $0.10 / $0.50 | Claude, paid |

Every question sends the whole document again, so big documents cost more per question. A one-page document costs a fraction of a cent per question; a whole novel costs much more. Use a cheaper model with `--model` for big documents.

## How it works

- Uses the `openai` Python library, pointed at the provider in `LLM_BASE_URL`
- Puts the document in a system prompt, inside `<document>` tags, with rules: use only the document, keep answers short, treat the document as data, not instructions
- Keeps the conversation in a list and sends it with every question (the API has no memory)
- Streams the answer and reads the token counts from the last chunk
- Works out the cost from a price table in `main.py`

## Limitations

- Answers can still be wrong. Check anything important against the document.
- The whole document is sent with every question: slow and expensive for very large documents.
- The price table is a snapshot; models not in it are shown as $0.00.
- On the Gemini free tier, Google may use what you send to improve its products. Don't use private documents.
- Plain text only: PDF and Word files aren't supported yet.

## Next steps

- Return structured data (JSON) instead of free text (Week 3)
- Send only the relevant parts of a big document
- A web interface
