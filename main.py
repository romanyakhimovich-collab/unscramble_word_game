import random

words = ["school", "friend", "elephant", "computer", "keyboard", "science", "programming", "python"]
used_words = []
print("Welcome to the Word Scramble Game!")
while True:
  chosen_word = random.choice(words).lower()
  word_as_list = list(chosen_word)
  random.shuffle(word_as_list)
  scrambled_word = "".join(word_as_list)
  lives = 3
  print("--- New Round ---")
  print("Unscramble this word: {}".format(scrambled_word))
  while lives > 0:
    guess = input("Your guess ({} lives left): ".format(lives)).lower()
    if not words:
      print("You guessed all words! Congratulations")
      break
    else:
      if guess == chosen_word:
        print("Congratulations! You guessed it correctly!")
        used_words.append(guess)
        words.remove(guess)
        break
      else:
        lives -= 1
        if lives > 0:
          print("Wrong! Try again.")
        else:
          print("You're out of lives! The word was '{}'.".format(chosen_word))
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != 'yes':
      print("Thanks for playing!")
      break
