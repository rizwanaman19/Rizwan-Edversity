"""Demo 3: argparse gives your program arguments, options and --help for free.

Try:
    python 03_argparse_demo.py --help
    python 03_argparse_demo.py sample.txt
    python 03_argparse_demo.py sample.txt --model gpt-5-nano --words 50
"""

import argparse

parser = argparse.ArgumentParser(description="A tiny demo of arguments and options.")
parser.add_argument("source", help="a .txt file or a web address")
parser.add_argument("--model", default="gemini-4-hydrogen", help="which AI model to use")
parser.add_argument("--words", type=int, default=100, help="how long the answer should be")
args = parser.parse_args()

print("source:", args.source)
print("model: ", args.model)
print("words: ", args.words, type(args.words))  # type=int turns "50" into the number 50
