import random
secert_number = random.randint(1,100) #this will make the secert number a random number between 1-100
print(
'''HEY, YOU THERE!
YEA, YOU.
You wanna play a game >:)
Oh yes, you do, you have no choice but to play.
We’ll play a guessing game,and I’ll blow up your pc if you don’t guess the number correctly.
But I’ll be fair, I’ll give you hints if the number is higher or lower, so you have a chance to keep your pc alive.
BUT I’ll only give you 10 chances to guess the right number.
Let's begin
'''
)
attempts = 10 #The amount of tries the user has.

while attempts >0:
  user_guess = int(input('Guess a number: '))
  if user_guess == secert_number:
    print('\nWOW, I can\'t believe it.\nYou guess the correct number\nWell a deal\'s a deal\nYou get to keep your pc...for now')
    break #This will stop the loop and stop the else to print if attempts is 0
  else:
    if user_guess > secert_number:
      print('tsk tsk...Too high :/')
    else:
      print('uh-oh it\'s too low D:')
    attempts -= 1
    print ('You have',attempts,'more tries\n')
  if attempts == 5:
    print ("Here's a hint since you'll struggling:\nThe number is between 1-100\n")
else:
  print("Tsk..Tsk\nThe number was",secert_number,"\nA deal's a deal\nSay good bye to your pc\nBOOOOOM!")