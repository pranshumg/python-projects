import random
from visual import logo, stages
from words import word_list

print(logo)
chosen_word = random.choice(word_list)
placeholder = ""
for letter in chosen_word:
    placeholder += "_"
lives = 6
game_over = False
correct_letters = []
while not game_over:
    print(f"Word to guess: {placeholder}")
    guess = input("Guess a letter: ")
    if guess in correct_letters:
        print(f"You've already guessed {guess}")
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
    print(display)
    print(stages[lives])
    if display == chosen_word:
        print("****************************YOU WIN!****************************")
        game_over = True
    elif lives == 0:
        print("****************************YOU LOSE!****************************")
        game_over = True
    else:
        print(f"****************************{lives}/6 LIVES LEFT****************************")








