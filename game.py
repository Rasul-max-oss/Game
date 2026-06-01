# game.py
import random

class Hero:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.gold = 0
    
    def find_treasure(self):
        treasure = random.randint(10, 50)
        self.gold += treasure
        print(f"💰 Нашел {treasure} золота! Всего: {self.gold}")
    
    def show_status(self):
        print(f"\n⚔️ {self.name} | ❤️ {self.hp} HP | 🪙 {self.gold} золота")

def main():
    hero = Hero("Воин")
    print("🎮 Игра 'Подземелье'")
    
    for day in range(1, 4):
        print(f"\n--- День {day} ---")
        hero.find_treasure()
        hero.show_status()

if __name__ == "__main__":
    main()