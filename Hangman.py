#Hangman game
# list of possible words
import random
words = ["shark", "gamer", "hungry", "obtuse"]

# Function for round explain what a function is
def round():
    current_word = list()
    chosen_word = list(words[random.randint(0, len(words) - 1)])
    discarded_letters = []
    lives = 10
    game_condition = True

    #Testing
    print(chosen_word)

    # Here I'm putting spaces into thecurrent word list
    print("The word chosen is: ")
    for i in range(0, len(chosen_word)):
        current_word.append("_")
        print("_", end = " ")

    # Asking player for letter
    player_letter = input("\nwould you like to guess the first letter? ").lower()

    # Loop where the thing keeps running until person runs out of lives (Game Condition) or they guess chosen word (!=)
    while (current_word != chosen_word and game_condition == True):
        # condition of if chosen word is right used to keep track of discarded words
        word_condition = False
        # making sure only 1 letter is chosen
        if (len(player_letter) != 1):
            player_letter = input("You need to pick only 1 letter for the guess try again: ")

        # checks for the player's letter in chosen word
        for i in range(0 , len(chosen_word)):
            if player_letter == chosen_word[i]:
                # Makes that specific letter in the sequence true and sets condition to true
                current_word[i] = player_letter
                word_condition = True
        # checks if the word before was chosen and tells you accordingly
        if (word_condition == True):
            print("Here are your discarded letters so far: " + str(discarded_letters))
            # joining the words into current word to show user
            player_letter = input("\nGood job the current word is " + " ".join(current_word) + " keep guessing: ").lower()
        else:
            discarded_letters.append(player_letter)
            print("Here are your discarded letters so far: " + str(discarded_letters))
            player_letter = input("Sorry that word was incoorect keep guessing: ").lower()
            # lowers lives over time
            lives -= 1
            # checks lives
            if lives == 0:
                game_condition = False
                break
    # winning or losing message
    if game_condition == True:
        print("Wow you did it the word was" + str(chosen_word))
    else:
        print("You failed all your lives are gone!")

# Start of the main thing
intro = input("Hello would you like to play Hangman? (Y/N)  ").upper()

# asking if they want to play or not
if intro == "Y":
    round()
else:
    print("Thanks for Playing!")