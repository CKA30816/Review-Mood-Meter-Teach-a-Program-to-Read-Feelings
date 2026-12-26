LEXICON = {
    "good": 2, "great": 3, "amazing": 3, "love": 3, "fast": 1, "worth": 2,
    "awesome": 3, "excellent": 3, "nice": 2, "perfect": 3,
    "bad": -2, "terrible": -3, "slow": -1, "broke": -2, "disappointed": -2,
    "awful": -3, "hate": -3, "poor": -2, "useless": -2,
}

NEGATIONS = {"not", "no", "never", "hardly"}
INTENSIFIERS = {"very": 2, "really": 2, "so": 2, "extremely": 3}

USE_BUT_RULE = False
USE_NEGATION_WINDOW = False
NEGATION_WINDOW = 3

PUNCTUATION = {".,!?:;\"'()"}

def clean_word (word):
    return word.lower().strip(PUNCTUATION)


def is_negation(word):
    return word in NEGATIONS or word.endswith("n't")



TEST_MESSAGES = [
    ("Congratulations! You WON a free iPhone. Click now to claim", "SPAM"),
    ("URGENT: verify your account or it will be blocked", "SPAM"),
    ("Claim your cash prize before midnight", "SPAM"),
    ("Hey, are we still meeting at 5?", "SAFE"),
    ("Your free coding class starts at 5 PM today", "SAFE"),
    ("Mom says dinner is ready, come down now", "SAFE"),
    ("W1NNER!!! cl1ck here for your pr1ze", "SPAM"),
    ("Limited offer: free cash for new users, claim now", "SPAM"),
    ("Click the link in the class group to join the free quiz now", "SAFE"),
    ("Your bank account statement for March is ready", "SAFE"),
]


def run_tests():
    correct = false_positives = false_negatives = 0
    for message, expected in TEST_MESSAGES:
        result = classify(message)
        if result == expected:
            correct += 1
            mark = "OK"
        elif result == "SPAM":
            false_positives += 1
            mark = "FP"
        else:
            false_negatives += 1
            mark = "FN"
        print(f"{mark}  {result}  score={spam_score(message):>2}  {message}")
    print(f"\nAccuracy: {correct}/{len(TEST_MESSAGES)}")
    print(f"False positives (safe messages blocked): {false_positives}")
    print(f"False negatives (spam that got through): {false_negatives}")


# Step 6: Live checker (already done for you)
if __name__ == "__main__":
    run_tests()
    print("\nType a message to check it, or 'quit' to stop.")
    while True:
        message = input("\n> ")
        if message.strip().lower() == "quit":
            break
        print(f"{classify(message)} | score: {spam_score(message)} | flagged: {explain(message)}")
