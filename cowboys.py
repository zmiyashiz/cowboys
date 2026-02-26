import random
class Character:
    def __init__(self, name, HP,medkit):
        self.name = name
        self.HP = HP
        self.medkit = medkit

    def shoot(self,target):
        target.HP -= 1
        print(f"{self.name} shot {target.name }!")
        print("-1 HP")

        
    def healing(self):
        if self.medkit == 0:
            print(f"{self.name} has no medkit!")
        else:
            self.medkit-=1
            self.HP += 1 
            print(f"{self.name} +1 HP!")
        
        
        

    def is_alive(self):
        print(f"{self.name} has {self.HP} HP!")
        
p1 = Character("Saul", 4, 1)
p2 = Character("Bob", 4, 1 )

while True:
    ch=int(input(f"\tInsert: \n1-Shooting\n 2-Healing\n 3-Checking \nYour choice: "))

    if ch == 1:
        print("______________")   
        p1.shoot(p2)
        print("______________")   
    elif ch == 2:
        print("______________")   
        p1.healing()
        print("______________")    

    elif ch == 3:
        print("______________")   
        p1.is_alive()
        p2.is_alive()
        print("______________")

    print(f"{p2.name}'s Turn:")   

    ch2=random.randint(1,2)

    if ch2 == 1:
         
        p2.shoot(p1)
        print("______________")   
    elif ch2 == 2:
           
        p2.healing()
        print("______________")    

    if p1.HP == 0:
        print(f"{p1.name} died! Try again!")
        break
    elif p2.HP == 0:
        print(f"{p2.name} died! Congrats!")
        break
