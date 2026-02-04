
import os

os.system

import random

sorteado = random.randint(1,10)
palpite = int(input("Digite seu palpite: "))

if palpite == sorteado:
    print("Acertou!")
else: 
    print("Errou! O número era:", sorteado)