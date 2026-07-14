import random
import sys

hangman_ascii = r"""
      _______
     |/      |
     |      (_)
     |      \|/
     |       |
     |      / \
     |
    _|___
"""

 
with open("words.txt", "r") as file:
    words_list = [line.strip() for line in file]

print("Hangman")

hangman_list = ['Head', 'Torso', 'Left arm', 'Right arm', 'left leg', 'right leg']
wrong_guess_list = []

word = random.choice(words_list)
word_letters = list(word)
letters_guessed = []

while True:  
    print(word)
    print(word_letters)
    print(wrong_guess_list)
    
    if wrong_guess_list == hangman_list:
        print("You lose!")
        print(hangman_ascii)
        sys.exit()
    
    if letters_guessed == word_letters:
        print(f"You got all letters, the word is {word}!")
        sys.exit()
        
    letter_guess = input("Guess a letter: ")
    
    if letter_guess in word:
        print(f"There is a {letter_guess} in the word")
        letters_guessed.append(letter_guess)
    else:
        print("Wrong")
        
    if len(wrong_guess_list) < len(hangman_list) and letter_guess not in word:
        wrong_guess_list.append(hangman_list[len(wrong_guess_list)])
        
