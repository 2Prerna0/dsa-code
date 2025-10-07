import random 
jackpot = random.randint(1, 100)
guess = int(input("NUmber Guess Karo: "))
count = 1
while guess != jackpot:
  if guess < jackpot:
     print("Galat!, guess Higher")
  else:
     print('galat! guess lower')
     
  guess = int(input("NUmber Guess Karo: "))  
  count += 1
else:
 print("Corerct Guess")
 print('attempts',count)
