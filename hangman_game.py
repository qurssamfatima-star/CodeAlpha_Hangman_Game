import random
def play_hangman():
    # 1. Predefined list of 5 words
    words = ["python", "programming", "hangman", "developer", "antigravity"]
    
    # 2. Select a random word from the list
    secret_word = random.choice(words)
    
    # 3. Track guessed letters
    guessed_letters = set()
    
    # 4. Limit incorrect guesses to 6
    incorrect_guesses_left = 6
    
    print("=" * 40)
    print("Welcome to Hangman!")
    print("=" * 40)
    print(f"I have selected a secret word. You have {incorrect_guesses_left} incorrect guesses allowed.")
    
    # 5. Game loop
    while incorrect_guesses_left > 0:
        # Display current progress of the secret word
        displayed_word = []
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word.append(letter)
            else:
                displayed_word.append("_")
        
        current_display = " ".join(displayed_word)
        print(f"\nWord: {current_display}")
        print(f"Incorrect guesses remaining: {incorrect_guesses_left}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        # Check if the player has guessed all letters
        if "_" not in displayed_word:
            print(f"\nCongratulations! You guessed the word: '{secret_word}'!")
            break
            
        # Get player input
        guess = input("Guess a letter: ").strip().lower()
        
        # Validate the input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single alphabetical letter.")
            continue
            
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
            
        # Add guess to the set of guessed letters
        guessed_letters.add(guess)
        
        # Check if the guessed letter is in the secret word
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            incorrect_guesses_left -= 1
            print(f"Oops! '{guess}' is not in the word.")
            
    else:
        # This block executes if the while loop completes without a break (meaning incorrect_guesses_left reaches 0)
        print(f"\nGame Over! You ran out of guesses. The word was '{secret_word}'.")
if __name__ == "__main__":
    play_hangman()