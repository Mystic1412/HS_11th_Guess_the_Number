import random
print(
'''HEY, YOU THERE!
YEA, YOU.
You wanna play a game >:)
Oh yes, you do, you have no choice but to play.
We’ll play a guessing game,and I’ll blow up your pc if you don’t guess the number correctly.
But I’ll be fair, I’ll give you hints if the number is higher or lower, so you have a chance to keep your pc alive.
You get to choose what difficulty you would like to play.
The more diffiult it is the more chances you get to guess the number.
Let's begin
'''
)
#this allows the user to choose what level of difficulty they want for the game
difficulty = int(input("What difficulty would you like:\n(1)Easy: 5 attempts 1-10\n(2)Medium: 15 attempts 1-100\n(3)Hard: 20 attempts 1-1000\nDifficulty: "))
if difficulty == 1:
  attempts = 5 #The amount of tries the user has.
  secert_number = random.randint(1,10) #this will make the secert number a random number between 1-10
elif difficulty == 2:
  attempts = 15
  secert_number = random.randint(1,100) #this will make the secert number a random number between 1-100
else:
  attempts = 20
  secert_number = random.randint(1,1000) #this will make the secert number a random number between 1-1000

while attempts >0:
  user_guess = int(input('\nGuess a number: '))
  if user_guess == secert_number:
    print('\nWOW, I can\'t believe it.\nYou guess the correct number\nWell a deal\'s a deal\nYou get to keep your pc...for now')
    break #This will stop the loop and stop the else to print if attempts is 0
  else:
    if user_guess > secert_number:
      print('tsk tsk...Too high :/')
    else:
      print('uh-oh it\'s too low D:')
    attempts -= 1
    print ('You have',attempts,'more tries')
else:
  print("Tsk..Tsk\nThe number was",secert_number,"\nA deal's a deal\nSay good bye to your pc\nBOOOOOM!")