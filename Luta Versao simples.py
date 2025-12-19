from random import randint
from time import sleep
ataque= randint(1,5)
ataqua= randint(1,5)
hp=15
ph=15
user=input("Qual vai ser o seu username?")
bot=input("E qual e o nome do Bot?")
print("Bem vindos Ladies and Gentlemans ao confronto do ano")
while hp>0 or ph>0:
    ataque = randint(1, 5)
    ataqua = randint(1, 5)
    hp=hp-ataque
    ph=ph-ataqua
    sleep(2)
    print(f"O {user} está com {hp}, levou {ataque} de dano")
    sleep(2)
    print(f"O {bot} está com {ph}, levou {ataqua} de dano")
    if hp<=0 or ph<=0:
        break
