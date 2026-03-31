import random


def get_secret_word():
    with open('words_alpha.txt') as f:
        words = [word.strip() for word in f if len(word.strip()) == 5]
    secret_word = random.choice(words)
    return secret_word


def create_display(guess, secret_word):
    result, game_won = check_word(guess, secret_word)  
    print("+---+---+---+---+---+")
    row = ""
    for letter, colour in result:
        if colour == "green":
            row += "\033[42m" + " " + letter + " " + "\033[0m" + "|"
        elif colour == "yellow":
            row += "\033[43m" + " " + letter + " " + "\033[0m" + "|"
        elif colour == "grey":
            row += "\033[0m" + " " + letter + " " + "\033[0m" + "|"
            
    print("|" + row)
    return game_won
        


def word_is_valid(guess, dictionary):
    if len(guess) != 5:
        return False
    if guess in dictionary:
        return True
    else:
        return False

def check_word(guess, secret_word):
    result = []
    for i, letter in enumerate(guess):
        if letter == secret_word[i]:
            result.append((letter, "green"))
        elif letter in secret_word:
            result.append((letter, "yellow"))
        else:
            result.append((letter, "grey"))
    
    # Check if all letters are green (word is correct)
    game_won = all(colour == "green" for letter, colour in result)
    return result, game_won 


        




def main():
    guesses_taken = 0
    game_won = False
    dictionary = set(word.strip() for word in open('words_alpha.txt'))
    secret_word = get_secret_word()
    previous_guesses = []
    print("Wordle")
    while not game_won and guesses_taken < 6:
        guess = input("ENTER YOUR GUESS: ").lower()
        if word_is_valid(guess, dictionary):
            guesses_taken += 1
            previous_guesses.append(guess)
            print("+---+---+---+---+---+")
            for previous_guess in previous_guesses:
                 game_won = create_display(previous_guess, secret_word)
            print("+---+---+---+---+---+")
        else:
            print("Not a valid word!")
    if game_won:
        print(f"You won, and got the word in {guesses_taken}!")
    else:
        print(f"Game over! The word was: {secret_word.upper()}")

main()


