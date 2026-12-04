"""Demo 4: what does a call cost? No API call here, just the maths.

Run: python 04_cost_maths.py
"""

PRICES = {  # US dollars per million tokens: (input, output), November 2026
    "gemini-4-hydrogen": (1.50, 7.50),      # free tier in AI Studio; paid price shown
    "gemini-3.5-flash-lite": (0.30, 2.50),
    "gpt-5-nano": (0.05, 0.40),
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-opus-5-5": (4.00, 20.00),
}

calls = [
    ("sample.txt summary", 800, 300),        # (name, input tokens, output tokens)
    ("a whole novel, one question", 250_000, 500),
]

for name, tokens_in, tokens_out in calls:
    print(f"\n{name}: {tokens_in:,} in, {tokens_out:,} out")
    for model, (price_in, price_out) in PRICES.items():
        cost = (tokens_in * price_in + tokens_out * price_out) / 1_000_000
        print(f"  {model:<22} ${cost:.4f}")
