# Markov Chain Text Generator

A simple, reproducible text generator based on word-level Markov Chains. This project demonstrates classic statistical text generation using transition probabilities learned from a corpus.

## 🎯 Overview

This Markov Chain text generator learns the probability of transitioning from one word (or n-gram of words) to the next word from a given corpus, then samples new text following those learned probabilities.

### How it differs from GPT-like models

- **Markov Chains**: Use only local transition statistics between tokens (words). The next word is sampled solely based on observed frequencies of what followed the previous word(s) in the corpus. There is no long-range memory beyond the chosen order (n-gram size).

- **GPT/Transformers**: Large neural networks trained with self-attention over huge datasets. They model long-range dependencies, context, and semantics across many tokens, and learn complex hierarchical representations.

In short, this Markov Chain is a classic statistical approach relying on historical frequencies, while GPT uses deep learning with attention mechanisms.

## 🚀 Quick Start

### Basic Usage

```bash
# Generate text from a string
python markov_text_generator.py --text "Your corpus text goes here." --length 50 --seed 42

# Generate text from a file
python markov_text_generator.py --file path/to/corpus.txt --length 80 --seed 123

# Interactive mode
python markov_text_generator.py
```

### Example Output

```
Sample 1 (seed=42):
from this text for testing the markov chain generator the quick brown fox jumps over the lazy dog this text

Sample 2 (seed=43):
quick brown fox jumps over the quick brown fox jumps over the generator learns patterns from this is a sample

Sample 3 (seed=44):
for testing the quick brown fox jumps over the generator learns patterns from this text based on those patterns from
```

## 📋 Features

- **Word-level Markov Chains**: Generate text based on word transition probabilities
- **Configurable Order**: Adjust the n-gram size (default: 1) for different levels of context
- **Reproducible Output**: Use seeds for consistent results
- **Multiple Input Sources**: Accept text from strings, files, or interactive input
- **No External Dependencies**: Uses only Python standard libraries
- **Robust Error Handling**: Graceful handling of edge cases and errors

## 🛠️ Installation

1. Clone or download this repository
2. Ensure you have Python 3.7+ installed
3. No additional dependencies required!

```bash
# Optional: Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the generator
python markov_text_generator.py --help
```

## 📖 Usage Examples

### Command Line Options

```bash
python markov_text_generator.py [OPTIONS]

Options:
  --file TEXT     Path to a text file to use as the corpus
  --text TEXT     Raw input text to use as the corpus
  --length INT    Number of words to generate (default: 50)
  --order INT     Order of the Markov Chain (n-gram size, default: 1)
  --seed INT      Random seed for reproducibility (default: 42)
  --help          Show this help message
```

### Interactive Mode

When run without arguments, the program enters interactive mode:

```bash
python markov_text_generator.py
```

You'll be prompted to:
1. Enter a file path or paste text directly
2. Specify the desired output length
3. Choose the Markov chain order
4. Set a random seed

### Advanced Examples

```bash
# Generate longer text with higher order
python markov_text_generator.py --text "Your corpus here" --length 200 --order 3

# Use a specific seed for reproducible results
python markov_text_generator.py --file novel.txt --length 100 --seed 12345

# Generate multiple samples with different seeds
python markov_text_generator.py --text "Sample text" --length 30 --seed 1
python markov_text_generator.py --text "Sample text" --length 30 --seed 2
```

## 🔧 How It Works

### 1. Text Preprocessing
- Converts text to lowercase
- Removes punctuation and special characters
- Splits into word tokens

### 2. Model Building
- Creates transition matrices for n-gram states
- Counts frequency of word transitions
- Converts counts to probability distributions

### 3. Text Generation
- Starts from a random state
- Samples next words based on learned probabilities
- Handles dead-ends by jumping to random states
- Ensures reproducible output with seeds

## 📊 Understanding the Output

The generator produces three samples by default, each with a different seed. This helps you see the variety of possible outputs from the same model.

### Factors Affecting Output Quality

1. **Corpus Size**: Larger, more diverse corpora produce better results
2. **Order**: Higher orders (2-3) capture more context but require more data
3. **Corpus Quality**: Well-structured, coherent text produces better generations
4. **Seed**: Different seeds produce different but equally valid outputs

## 🧪 Testing

```bash
# Test with a simple corpus
python markov_text_generator.py --text "Hello world. Hello there. World is beautiful." --length 10

# Test with a larger file
python markov_text_generator.py --file sample_text.txt --length 50
```

## 🤝 Contributing

Feel free to contribute improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

This implementation demonstrates fundamental concepts in:
- Natural Language Processing
- Statistical Text Generation
- Markov Chain Theory
- Probability and Random Sampling

Perfect for educational purposes and understanding the basics of text generation before diving into more complex neural network approaches.
