"""
Markov Chain Text Generator (Word-level)

Overview
--------
This script implements a simple, reproducible text generator based on a word-level
Markov Chain. It learns the probability of transitioning from a word (or n-gram
of words) to the next word from a given corpus, then samples new text following
those learned probabilities.

How this differs from GPT-like models
-------------------------------------
- Markov Chains: Use only local transition statistics between tokens (words).
  The next word is sampled solely based on observed frequencies of what followed
  the previous word(s) in the corpus. There is no long-range memory beyond the
  chosen order (n-gram size).
- GPT/Transformers: Large neural networks trained with self-attention over huge
  datasets. They model long-range dependencies, context, and semantics across
  many tokens, and learn complex hierarchical representations.

In short, this Markov Chain is a classic statistical approach relying on
historical frequencies, while GPT uses deep learning with attention mechanisms.

Personal note
-------------
"I implemented a Markov Chain–based text generator that learns the probability
of word transitions from a given corpus. Unlike deep learning models such as
GPT, which use transformers and attention mechanisms, this project demonstrates
the classic statistical approach where the next word is predicted purely on
historical frequencies. It helped me strengthen my understanding of probabilistic
models, randomness in text generation, and the difference between rule-based vs.
AI-driven text generation."

Usage examples
--------------
1) From a raw text string:
   python markov_text_generator.py --text "Your corpus text goes here." --length 50 --seed 42

2) From a file on disk:
   python markov_text_generator.py --file path/to/corpus.txt --length 80 --seed 123

3) Interactive mode (no flags):
   python markov_text_generator.py

Notes
-----
- Output is reproducible via the --seed argument.
- Uses only Python standard libraries.
"""

from __future__ import annotations

import argparse
import random
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, MutableMapping, Sequence, Tuple


def preprocess_text(raw_text: str) -> List[str]:
    """Lowercase and remove unwanted symbols, returning a list of word tokens.

    This function keeps only letters, digits, and spaces. Punctuation and other
    symbols are removed to simplify modeling.
    """
    if not raw_text:
        return []
    text = raw_text.lower()
    # Replace any non-alphanumeric characters with a space
    text = re.sub(r"[^a-z0-9\s]+", " ", text)
    # Collapse multiple spaces to a single space
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    return text.split(" ")


def build_markov_model(words: Sequence[str], order: int = 1) -> Dict[Tuple[str, ...], Counter]:
    """Build a word-level Markov model of the specified order.

    Returns a mapping from state (tuple of `order` words) to a Counter of next words.
    """
    if order < 1:
        raise ValueError("order must be >= 1")

    transitions: Dict[Tuple[str, ...], Counter] = defaultdict(Counter)
    if len(words) <= order:
        return transitions

    for i in range(len(words) - order):
        state = tuple(words[i : i + order])
        next_word = words[i + order]
        transitions[state][next_word] += 1

    return transitions


def convert_counts_to_probabilities(
    transitions: Mapping[Tuple[str, ...], Counter]
) -> Dict[Tuple[str, ...], Tuple[List[str], List[float]]]:
    """Convert transition counts to discrete probability distributions.

    For each state, returns a tuple of (next_words, probabilities) aligned by index.
    """
    model_probs: Dict[Tuple[str, ...], Tuple[List[str], List[float]]] = {}
    for state, counter in transitions.items():
        next_words = list(counter.keys())
        counts = list(counter.values())
        total = float(sum(counts))
        if total == 0.0:
            continue
        probs = [c / total for c in counts]
        model_probs[state] = (next_words, probs)
    return model_probs


def _choose_random_state(states: Sequence[Tuple[str, ...]]) -> Tuple[str, ...]:
    """Choose a random starting state from available states."""
    return random.choice(states)


def generate_text(
    model_probs: Mapping[Tuple[str, ...], Tuple[List[str], List[float]]],
    length: int,
    seed: int = 42,
    order: int = 1,
) -> str:
    """Generate text of `length` tokens from a probability model.

    - If the chain reaches a dead-end (no outgoing edges), a new random state is chosen.
    - The result is reproducible given the same `seed` and model.
    """
    if not model_probs:
        return ""
    if length <= 0:
        return ""

    random.seed(seed)
    all_states = list(model_probs.keys())
    state = _choose_random_state(all_states)

    # Initialize output with the starting state
    output_tokens: List[str] = list(state)

    # We already have `order` tokens; generate the rest
    tokens_to_generate = max(0, length - len(output_tokens))

    for _ in range(tokens_to_generate):
        if state not in model_probs:
            # Dead-end or unseen state: jump to a random state
            state = _choose_random_state(all_states)
            output_tokens.extend(list(state))
            # Ensure we do not exceed the requested length dramatically
            if len(output_tokens) >= length:
                break

        next_words, probabilities = model_probs[state]
        # Sample next word according to learned probabilities
        next_word = random.choices(next_words, weights=probabilities, k=1)[0]
        output_tokens.append(next_word)

        # Advance the state window
        if order == 1:
            state = (next_word,)
        else:
            state = tuple((list(state) + [next_word])[1:])

        if len(output_tokens) >= length:
            break

    # Trim in case we overshot due to a dead-end jump
    return " ".join(output_tokens[:length])


def load_text_from_file(path_str: str) -> str:
    path = Path(path_str)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"File not found: {path_str}")
    return path.read_text(encoding="utf-8", errors="ignore")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Word-level Markov Chain text generator. Provide either --file or --text.\n"
            "Reproducible via --seed."
        )
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--file",
        type=str,
        help="Path to a text file to use as the corpus.",
    )
    group.add_argument(
        "--text",
        type=str,
        help="Raw input text to use as the corpus.",
    )
    parser.add_argument(
        "--length",
        type=int,
        default=50,
        help="Number of words to generate (default: 50).",
    )
    parser.add_argument(
        "--order",
        type=int,
        default=1,
        help="Order of the Markov Chain (n-gram size, default: 1).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducibility (default: 42).",
    )
    return parser.parse_args()


def run_interactive() -> Tuple[str, int, int, int]:
    print("No --file or --text provided. Enter interactive mode.\n")
    file_or_text = input("Enter path to a text file (leave blank to paste text): ").strip()
    if file_or_text:
        try:
            raw_text = load_text_from_file(file_or_text)
        except Exception as exc:  # noqa: BLE001
            print(f"Error reading file: {exc}")
            raw_text = ""
    else:
        print("Paste your corpus text. End with an empty line.")
        lines: List[str] = []
        while True:
            line = input()
            if not line:
                break
            lines.append(line)
        raw_text = "\n".join(lines)

    try:
        length = int(input("Desired generated length (words, default 50): ") or "50")
    except ValueError:
        length = 50

    try:
        order = int(input("Order (n-gram size, default 1): ") or "1")
    except ValueError:
        order = 1

    try:
        seed = int(input("Random seed (default 42): ") or "42")
    except ValueError:
        seed = 42

    return raw_text, length, order, seed


def main() -> None:
    args = parse_args()

    if args.file:
        raw_text = load_text_from_file(args.file)
    elif args.text:
        raw_text = args.text
    else:
        raw_text, args.length, args.order, args.seed = run_interactive()

    words = preprocess_text(raw_text)
    if len(words) == 0:
        print("Corpus is empty after preprocessing. Provide more text.")
        return

    transitions = build_markov_model(words, order=args.order)
    model_probs = convert_counts_to_probabilities(transitions)
    if not model_probs:
        print("Model is empty. Try a larger corpus or lower order.")
        return

    # Demonstrate with three samples using deterministic seeds
    for i in range(3):
        sample_seed = args.seed + i
        generated = generate_text(
            model_probs=model_probs,
            length=max(1, args.length),
            seed=sample_seed,
            order=args.order,
        )
        print(f"\nSample {i + 1} (seed={sample_seed}):\n{generated}")


if __name__ == "__main__":
    main()


