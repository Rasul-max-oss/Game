import random

while True:
    d = input("Нажми Enter, чтобы начать игру") 
    coin = random.choice(["Орел", "Решка"])
    print("Монетка упала на: " + coin)