import random
import sys
 
with open("words.txt", "r") as file:
    words_list = [line.strip() for line in file]

print("Hangman")

word = random.choice(words_list)
word_letters = list(word)
letters_guessed = []

while True:  
    print(word)
    print(word_letters)
    
    if letters_guessed == word_letters:
        print(f"You got all letters, the word is {word}!")
        sys.exit()
        
    letter_guess = input("Guess a letter: ")
    
    if letter_guess in word:
        print(f"There is a {letter_guess} in the word")
        letters_guessed.append(letter_guess)
    else:
        print("Wrong")
        
    print(letters_guessed)
