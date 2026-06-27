import random
words = ["python","hangman","vscode","typing","game"]
word = random.choice(words)
guessed = []
attempts = 6
while attempts > 0:
    display = "".join(i if i in guessed else "_" for i in word)
    print("\nword:",display)
    if display == word:
        print("you won!")
        break

    guess = input("guess a letter:").lower()
    if guess in guessed:
        print ("you already guessed that!")
        continue
    guessed.append(guess)
    if guess not in word:
        attempts -= 1
        print(f"wrong! attempts left:{attempts}")
    if attempts == 0:
       print("game over ! word was:",word)