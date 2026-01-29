from personagem import Personagem
class Herois(Personagem):
    inventario = []
    def __init__(self, nome, equipamento, dano,vida,especial,nivel):
        super().__init__(nome,equipamento,dano,vida,nivel)
        self.especial = especial
        Herois.inventario.append(self)

    def __str__(self):
        for i in range(len(self.inventario)):
            return f'{i}- {self.inventario}'

    def exibir_status(self,vida_maxima):
        print(f'|♡ Vida {self.vida}/{vida_maxima}')
        print(f'|☆ Nivel {self.nivel}')
        input('Precione a tecla "Enter ⏎" para continuar...')

    def tela_de_morte(self,kill_monstro,kill_boss):
        print(f'''
               you are dead!
              
        Nivel alcançado: {self.nivel}
        Mosntros mortos: {kill_monstro}
        Chefes mortos: {kill_boss}
        ''')
        