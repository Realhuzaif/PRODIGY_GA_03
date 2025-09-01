#!/usr/bin/env python3
"""
Demonstration script for the Markov Text Generator

This script showcases various capabilities of the Markov generator
with different types of text corpora.
"""

from markov_text_generator import (
    preprocess_text,
    build_markov_model,
    convert_counts_to_probabilities,
    generate_text,
)


def demo_simple_text():
    """Demonstrate with a simple text corpus."""
    print("=" * 60)
    print("DEMO 1: Simple Text Corpus")
    print("=" * 60)
    
    corpus = """
    The cat sat on the mat. The dog ran in the park. 
    The cat and dog played together. The cat chased the dog.
    The dog barked at the cat. They became friends.
    """
    
    print(f"Original corpus:\n{corpus.strip()}\n")
    
    words = preprocess_text(corpus)
    transitions = build_markov_model(words, order=1)
    model = convert_counts_to_probabilities(transitions)
    
    print("Generated text (order=1):")
    for i in range(3):
        generated = generate_text(model, length=15, seed=100 + i, order=1)
        print(f"Sample {i+1}: {generated}")
    
    print("\n" + "-" * 60)


def demo_higher_order():
    """Demonstrate higher order Markov chains."""
    print("DEMO 2: Higher Order Markov Chains")
    print("=" * 60)
    
    corpus = """
    I love programming in Python. Python is a great language.
    I also love machine learning. Machine learning is fascinating.
    Python makes machine learning easy. I love the simplicity.
    """
    
    print(f"Original corpus:\n{corpus.strip()}\n")
    
    words = preprocess_text(corpus)
    
    for order in [1, 2]:
        print(f"Order {order} Markov Chain:")
        transitions = build_markov_model(words, order=order)
        model = convert_counts_to_probabilities(transitions)
        
        for i in range(2):
            generated = generate_text(model, length=12, seed=200 + i, order=order)
            print(f"  Sample {i+1}: {generated}")
        print()
    
    print("-" * 60)


def demo_technical_text():
    """Demonstrate with technical/scientific text."""
    print("DEMO 3: Technical Text")
    print("=" * 60)
    
    corpus = """
    Machine learning algorithms can be broadly categorized into supervised learning, 
    unsupervised learning, and reinforcement learning. Supervised learning involves 
    training a model on labeled data, while unsupervised learning finds patterns 
    in unlabeled data. Reinforcement learning involves an agent learning to make 
    decisions by taking actions in an environment to achieve maximum cumulative reward.
    """
    
    print(f"Original corpus:\n{corpus.strip()}\n")
    
    words = preprocess_text(corpus)
    transitions = build_markov_model(words, order=2)
    model = convert_counts_to_probabilities(transitions)
    
    print("Generated technical text (order=2):")
    for i in range(3):
        generated = generate_text(model, length=25, seed=300 + i, order=2)
        print(f"Sample {i+1}: {generated}")
    
    print("\n" + "-" * 60)


def demo_creative_writing():
    """Demonstrate with creative writing text."""
    print("DEMO 4: Creative Writing")
    print("=" * 60)
    
    corpus = """
    The stars twinkled in the night sky like diamonds scattered on black velvet. 
    A gentle breeze whispered through the trees, carrying the sweet scent of 
    blooming flowers. The moon cast its silver light upon the earth, creating 
    shadows that danced in the wind. It was a magical evening filled with 
    wonder and possibility.
    """
    
    print(f"Original corpus:\n{corpus.strip()}\n")
    
    words = preprocess_text(corpus)
    transitions = build_markov_model(words, order=1)
    model = convert_counts_to_probabilities(transitions)
    
    print("Generated creative text (order=1):")
    for i in range(3):
        generated = generate_text(model, length=20, seed=400 + i, order=1)
        print(f"Sample {i+1}: {generated}")
    
    print("\n" + "-" * 60)


def demo_model_statistics():
    """Show statistics about the Markov model."""
    print("DEMO 5: Model Statistics")
    print("=" * 60)
    
    corpus = """
    The quick brown fox jumps over the lazy dog. This is a classic pangram 
    that contains every letter of the English alphabet at least once. 
    Pangrams are often used to display font samples and test keyboards.
    """
    
    words = preprocess_text(corpus)
    print(f"Corpus statistics:")
    print(f"  Total words: {len(words)}")
    print(f"  Unique words: {len(set(words))}")
    print(f"  Vocabulary: {sorted(set(words))}")
    
    for order in [1, 2]:
        transitions = build_markov_model(words, order=order)
        model = convert_counts_to_probabilities(transitions)
        
        print(f"\nOrder {order} model statistics:")
        print(f"  Number of states: {len(model)}")
        
        # Show some transition probabilities
        print(f"  Sample transitions:")
        for i, (state, (next_words, probs)) in enumerate(model.items()):
            if i >= 3:  # Show only first 3 states
                break
            print(f"    {state} -> {list(zip(next_words, [f'{p:.3f}' for p in probs]))}")
    
    print("\n" + "-" * 60)


def main():
    """Run all demonstrations."""
    print("🎭 MARKOV CHAIN TEXT GENERATOR DEMONSTRATIONS")
    print("=" * 60)
    print("This script demonstrates various capabilities of the Markov generator.\n")
    
    try:
        demo_simple_text()
        demo_higher_order()
        demo_technical_text()
        demo_creative_writing()
        demo_model_statistics()
        
        print("\n🎉 All demonstrations completed successfully!")
        print("\nTo try the generator yourself:")
        print("  Command line: python markov_text_generator.py --help")
        print("  GUI version:  python markov_gui.py")
        print("  Run tests:    python test_markov.py")
        
    except Exception as e:
        print(f"❌ Error during demonstration: {e}")


if __name__ == "__main__":
    main()

