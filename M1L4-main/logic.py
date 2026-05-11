from random import randint
import requests
from datetime import datetime
from datetime import timedelta
class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer,):

        self.pokemon_trainer = pokemon_trainer   
        self.hp = randint(90, 320)
        self.power = randint(50, 120)

        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.last_feed_time  = datetime.now()
        
        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['home']['front_default'])
        else:
            return "Pikachu"

    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    def get_ability(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['abilities']['ability']['name'])
        else:
            return "Pikachu"


    # Метод класса для получения информации
    def info(self):
        return f"The name of your Pokemon is: {self.name}, the hp is: {self.hp}, and the power is: {self.power}"
        
    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def attack(self, enemy):
        if isinstance(enemy, Wizard): # Проверка на то, что enemy является типом данных Wizard (является экземпляром класса Волшебник)
            chance = randint(1,5)
            if chance == 1:
                return "The Wizard Pokemon used his shield during the battle"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"battle @{self.pokemon_trainer} with @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Victory @{self.pokemon_trainer} over @{enemy.pokemon_trainer}! "
    
    def feed(self, feed_interval = 20, hp_increase = 10 ):
        current_time = datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time+delta_time}"
class Wizard(Pokemon):
    def feed(self):
        return super().feed(hp_increase=20)
    
class Fighter(Pokemon):
    def attack(self, enemy):
        super_power = randint(150,200)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return result + f"\nFighter used his super power:{super_power} "
    def feed(self):
        return super().feed(feed_interval=10)