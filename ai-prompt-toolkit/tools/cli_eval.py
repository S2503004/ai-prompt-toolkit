#!/usr/bin/env python3
"""Simple CLI to evaluate a prompt quickly."""
import sys, json
from app.evaluator import evaluate_prompt

def main():
    if len(sys.argv) < 2:
        print("Usage: cli_eval.py 'Your prompt here'")
        sys.exit(2)
    prompt = sys.argv[1]
    result = evaluate_prompt(prompt, {})
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
