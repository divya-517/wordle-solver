from __future__ import annotations
from collections import Counter
from typing import List

GREEN = "G"
YELLOW = "Y"
GRAY = "X"

def load_words(path: str = "words.txt") -> List[str]:
    """Loads 5-letter alphabetic words, lowercased."""
    with open(path, "r", encoding="utf-8") as f:
        words = [line.strip().lower() for line in f if line.strip()]
    words = [w for w in words if len(w) == 5 and w.isalpha()]
    if not words:
        raise ValueError("words.txt has no valid 5-letter words.")
    return words

def feedback_pattern(secret: str, guess: str) -> List[str]:
    """
    Returns Wordle-style feedback for guess vs secret (handles duplicates properly):
    - First mark greens and decrement counts
    - Then mark yellows up to remaining counts
    """
    secret = secret.lower()
    guess = guess.lower()

    result = [GRAY] * 5
    remaining = Counter(secret)

    # Greens first
    for i in range(5):
        if guess[i] == secret[i]:
            result[i] = GREEN
            remaining[guess[i]] -= 1

    # Yellows next
    for i in range(5):
        if result[i] == GREEN:
            continue
        if remaining[guess[i]] > 0:
            result[i] = YELLOW
            remaining[guess[i]] -= 1

    return result

def filter_candidates(candidates: List[str], guess: str, feedback: str) -> List[str]:
    """
    Keep only candidate words that would produce the SAME feedback
    if they were the secret word.
    This is the cleanest and most correct way to handle all constraints.
    """
    feedback = feedback.upper()
    kept = []
    for cand in candidates:
        pat = "".join(feedback_pattern(cand, guess))
        if pat == feedback:
            kept.append(cand)
    return kept

def suggest_guesses(candidates: List[str], top_n: int = 10) -> List[str]:
    """
    Suggest guesses by scoring words based on letter frequency across remaining candidates.
    - Scores unique letters higher (to avoid double-counting duplicates)
    - Encourages coverage of common letters to eliminate possibilities faster
    """
    if not candidates:
        return []

    # Frequency of each letter among remaining candidates (unique per word)
    freq = Counter()
    for w in candidates:
        for ch in set(w):
            freq[ch] += 1

    def score(word: str) -> int:
        return sum(freq[ch] for ch in set(word))

    ranked = sorted(candidates, key=lambda w: score(w), reverse=True)
    return ranked[:top_n]
