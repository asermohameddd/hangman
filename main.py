import random
import hangman_shapes
import hangman_words

print(hangman_shapes.LOGO)

random_word = random.choice(hangman_words.words)

letters_number = len(random_word)
underscores = 0
while letters_number > underscores:
    print("_", end="")
    underscores+=1

game_over = False
player_word = []
letters_used = []
print(hangman_shapes.hangman_shapes[0])
lives = 0

while game_over!= True:
    lives_remained = 6-lives
    print(f"==================================You 've {lives_remained}/6 lives left==================================")
    letter_guessed = input("\nGuess a letter: ").lower()
    

    if letter_guessed not in random_word and letter_guessed not in letters_used:
        lives += 1
        print(f"You've guessed {letter_guessed} and it's not in the word so you lost a live")
        if lives == 6:
            game_over = True
            print("*************************You lose*************************")
            print(f"The word is: {random_word}")

    if letter_guessed in letters_used:
        print(f"The letter ({letter_guessed}) was guessed before")
    letters_used.append(letter_guessed)
    display = ""

    for letter in random_word:
        if letter == letter_guessed:
            display += letter
            player_word.append(letter)
        elif letter in player_word:
            display+= letter
        else:
            display += "_"

    print(display)
    if "_" not in display:
        game_over = True
        print("*************************You Win*************************")

    print(hangman_shapes.hangman_shapes[lives])
