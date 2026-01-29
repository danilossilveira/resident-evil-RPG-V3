import random
from luta import *
class Inventario:

    def drop_consumiveis(self):
        consumiveis = {
        1: 'Erva verde',
        2: 'Erva amarela',
        3: 'Spray',
        4: 'Estamina',
        5: 'Barre de proteina'
    } 
        drop = random.randint(1,5)
        personagem_escolhido.inventario.append(consumiveis[drop])
        print(f' O {inimigo_escolhido.nome} dropou um {consumiveis[drop]}')
   