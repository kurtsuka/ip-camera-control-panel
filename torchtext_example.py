"""
Example script demonstrating torchtext usage.
This can be run in a Jupyter notebook or as a standalone Python script.
"""

import torch
from torch import nn
from torch.utils.data import DataLoader

# torchtext latest API
from torchtext.datasets import IMDB
from torchtext.data.utils import get_tokenizer
from torchtext.vocab import build_vocab_from_iterator

print("✓ All torchtext imports successful!")
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")


def yield_tokens(data_iter, tokenizer):
    """Helper function to yield tokens from dataset."""
    for _, text in data_iter:
        yield tokenizer(text)


def setup_text_pipeline():
    """
    Setup a basic text processing pipeline using torchtext.
    This demonstrates the correct way to import and use torchtext components.
    """
    # Initialize tokenizer
    tokenizer = get_tokenizer('basic_english')

    # Load training data
    train_iter = IMDB(split='train')

    # Build vocabulary
    vocab = build_vocab_from_iterator(
        yield_tokens(train_iter, tokenizer),
        specials=["<unk>", "<pad>"],
        min_freq=5
    )
    vocab.set_default_index(vocab["<unk>"])

    print(f"Vocabulary size: {len(vocab)}")

    return tokenizer, vocab


if __name__ == "__main__":
    print("\n" + "="*50)
    print("Setting up text processing pipeline...")
    print("="*50 + "\n")

    try:
        tokenizer, vocab = setup_text_pipeline()
        print("\n✓ Text pipeline setup complete!")

        # Example usage
        sample_text = "This is a sample text for demonstration."
        tokens = tokenizer(sample_text)
        indices = [vocab[token] for token in tokens]

        print(f"\nSample text: {sample_text}")
        print(f"Tokens: {tokens}")
        print(f"Indices: {indices}")

    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nMake sure you have installed the requirements:")
        print("  pip install -r requirements.txt")
