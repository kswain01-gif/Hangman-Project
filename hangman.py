# Import statements: DO NOT delete these! DO NOT write code above this!
from random import randrange
from string import *

# -----------------------------------
# Helper code
# (you don't need to understand this helper code)
# Import hangman words

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print ("Loading word list from file...")                    # had to add the missing parenethesis ()
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')                       # was getting error, had to remove 0
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()                                     # also got error here, had to fix format to line.split() 
    print ("  ", len(wordlist), "words loaded.")                # had to add the missing parenethesis ()
    print ("Enter play_hangman() to play a game of hangman!")   # had to add the missing parenethesis ()
    return wordlist

# actually load the dictionary of words and point to it with 
# the words_dict variable so that it can be accessed from anywhere
# in the program
words_dict = load_words()


# Run get_word() within your program to generate a random secret word
# by using a line like this within your program:
# secret_word = get_word()

def get_word():
    """
    Returns a random word from the word list
    """
    word=words_dict[randrange(0,len(words_dict))]
    return word

# end of helper code
# -----------------------------------


# CONSTANTS
MAX_GUESSES = 6

# GLOBAL VARIABLES 
secret_word = 'claptrap' 
letters_guessed = []

# From part 3b:
def word_guessed():
    '''
    Returns True if the player has successfully guessed the word,               
    and False otherwise.
    '''
    global secret_word
    global letters_guessed

    ####### YOUR CODE HERE ######
    #return True if player has successfully guessed the word
    #want to use a loop
    #reference this from problem 1
        # def for_for_all(some_list):
        # all_less_than_6 = True
        # for val in some_list:
        #     if val >= 6:
        #     all_less_than_6 = False
        # return all_less_than_6
    #i think it is easier to loop over secret word
    for letter in secret_word:
        if letter not in letters_guessed:
            return False 
    return True 

def print_guessed():
    '''
    Prints out the characters you have guessed in the secret word so far
    '''
    global secret_word
    global letters_guessed
    
    ####### YOUR CODE HERE ######
    pass # This tells your code to skip this function; delete it when you
         # start working on this function

def play_hangman():
    # Actually play the hangman game
    global secret_word                      #string, the word they are trying to guess
    global letters_guessed                  #list of letters they have guessed so far
    # Put the mistakes_made variable here, since you'll only use it in this function
    mistakes_made = 0           #a count of wrong guesses they have made so far int

    # Update secret_word. Don't uncomment this line until you get to Step 8.
    # secret_word  = get_word()

    ####### YOUR CODE HERE ######
    secret_word = 'claptrap'

    return None
