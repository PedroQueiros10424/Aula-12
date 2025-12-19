from time import sleep
segundos=int(input("Quantos segundos deseja ter na sua contagem?"))
for x in range(segundos):
    print(segundos-x)
    sleep(1)
print("Lançar!")