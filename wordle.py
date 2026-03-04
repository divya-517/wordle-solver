import random
from collections import Counter
from solver import load_words, feedback_pattern, filter_candidates, suggest_guesses

GREEN = "G"
YELLOW = "Y"
GRAY = "X"

def play():
    words = load_words("words.txt")
    secret = random.choice(words)

    candidates = words[:]  # start with all possible answers
    history = []  # list of (guess, feedback_str)

    print("Wordle (terminal) — feedback: G=green, Y=yellow, X=gray")
    # Uncomment to debug:
    # print("SECRET:", secret)

    for attempt in range(1, 7):
        # Show solver suggestions before the guess (after attempt 1 too)
        if len(candidates) > 0:
            top = suggest_guesses(candidates, top_n=8)
            print("\nSuggestions:", ", ".join(top[:5]))
            print(f"Candidates left: {len(candidates)}")

        guess = input(f"\nAttempt {attempt}/6 — Enter a 5-letter word: ").strip().lower()

        if len(guess) != 5 or not guess.isalpha():
            print("Invalid. Must be exactly 5 letters.")
            continue

        # We allow guesses not in words.txt (optional); if you want to restrict, uncomment:
        # if guess not in words:
        #     print("Not in word list.")
        #     continue

        fb_list = feedback_pattern(secret, guess)
        fb = "".join(fb_list)
        history.append((guess, fb))

        print("Feedback:", " ".join([f"{c.upper()}:{t}" for c, t in zip(guess, fb_list)]))

        if guess == secret:
            print("\n✅ You got it!")
            return

        # Filter candidates based on this guess + feedback
        candidates = filter_candidates(candidates, guess, fb)

    print(f"\n❌ Out of tries. The word was: {secret.upper()}")

if __name__ == "__main__":
    play()
