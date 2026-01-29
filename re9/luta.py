import random
import time
import os
from inimigo import Inimigo
from herois import Herois
from cores import Cores

class Luta():
    
    inventario = []
    def __init__(self, nome, equipamento,dano,vida,especial, nivel):
        self.nome = nome
        self.equipamento = equipamento
        self.dano = dano
        self.vida = vida
        self.especial = especial
        self.nivel = nivel
        Luta.inventario.append(self)
    
    def __str__(self):
        return (f'Nome: {self.nome} \nEquipamento: {self.equipamento} \nDano: {self.dano} \nVida: {self.vida} \nEspecial: {self.especial}')

    def voltar_menu():        
        input('ENTER para voltar ao menu')
        os.system('cls')
        Luta.escolher_personagem(Luta)


    def escolher_personagem(self):
        try:
            personagens = {
                1: self.leon_kennedy,
                2: self.chris_redfield,
                3: self.ethan,
                4: self.ada_wong,
                5: self.jill_valentine,
                6: self.hunk
                    }
            escolha = int(input('''Escolha seu personagem
        1- Leon
        2-Chris
        3-Ethan
        4-Ada
        5-Jill
        6-Hunk
        \n'''))
            if escolha not in personagens:
                print('Essa escolha não exise')
                Luta.escolher_personagem(Luta)

            personagem_escolhido.__dict__.update(personagens[escolha].__dict__)
            print(personagem_escolhido, '\n')  
        except: print('Escolha uma opção válida')
    
    def escolher_inimigo(self):     
        numero_inimigo = int(random.randint(1,12))
        inimigos = {
            1: self.nemesis,
            2: self.mr_x,
            3: self.inimigos_1,
            4: self.inimigos_2,
            5: self.inimigos_3,
            6:self.inimigos_1,
            7:self.inimigos_3,
            8:self.inimigos_2,
            9:self.inimigos_3,
            10:self.inimigos_2,
            11:self.inimigos_1,
            12:self.inimigos_1
            }
        inimigo_escolhido.__dict__.update(inimigos[numero_inimigo].__dict__)
        print(f'{inimigo_escolhido.nome} Vai te atacar!')


    def especial(self):

            if personagem_escolhido.nome == self.ethan.nome:
                    personagem_escolhido.vida = (personagem_escolhido.vida + int(15))
                    print(f'{Cores.AZUL}Você regenerou 15 de vida\n{Cores.RESET}')
            #Leon        
            elif personagem_escolhido.nome == self.leon_kennedy.nome:
                    personagem_escolhido.vida = (personagem_escolhido.vida + inimigo_escolhido.dano)
                    print(f'{Cores.AZUL}Leon deu um  mortal e desviou do ataque\n{Cores.RESET}')
            #Chris        
            elif personagem_escolhido.nome == self.chris_redfield.nome:
                chance = 12
            #Ada    
            elif personagem_escolhido.nome == self.ada_wong.nome:

                    personagem_escolhido.dano = (personagem_escolhido.dano + personagem_escolhido.dano)
                    print(f'{Cores.AZUL}Dano multiplicado\n{Cores.RESET}')
            #Hunk        
            elif personagem_escolhido.nome == self.hunk.nome:
                hitkill = random.randint(1,5)
                probabildade = random.randint(1,5)
                if hitkill == probabildade:
                    print(f'{Cores.AZUL}PESCOÇO DO INIMIGO QUEBRADO\n{Cores.RESET}')
                    inimigo_escolhido.vida = 0
            #Jill
            elif personagem_escolhido.nome == self.jill_valentine.nome:
                if personagem_escolhido.vida <= 130 and personagem_escolhido.vida > 100:
                    personagem_escolhido.dano = 15
                elif personagem_escolhido.vida <= 100 and personagem_escolhido.vida > 70:
                    personagem_escolhido.dano = 16
                elif personagem_escolhido.vida <= 70 and personagem_escolhido.vida > 30:
                    personagem_escolhido.dano = 17
                elif personagem_escolhido.vida <= 30 and personagem_escolhido.vida > 15:
                    personagem_escolhido.dano = 19
                else:
                    personagem_escolhido.dano = 35   
                    print(f'{Cores.AZUL}DANO EXTRA\n{Cores.RESET}')        

    def dano_critico(self):
            dano_critico = 0
            dano_critico = (personagem_escolhido.dano + personagem_escolhido.dano * 1.5)
            inimigo_escolhido.vida = (inimigo_escolhido.vida - dano_critico)
            print(f'{Cores.VERMELHO}CRITICO🔥! Você deu {dano_critico} de dano no {inimigo_escolhido.nome}, e ele ficou com {inimigo_escolhido.vida} de vida{Cores.RESET}\n')
            
    def ataque_normal(self):                 
        inimigo_escolhido.vida = (inimigo_escolhido.vida - personagem_escolhido.dano)
        print(f'Você atacou o {inimigo_escolhido.nome}, e ele ficou com {inimigo_escolhido.vida} de vida\n') if inimigo_escolhido.vida > 50 else print(f'O inimigo ficou com apenas {inimigo_escolhido.vida} de vida, você está quase\n')               

    def ataque_inimigo(self):
        personagem_escolhido.vida = (personagem_escolhido.vida - inimigo_escolhido.dano)
        print(f'{inimigo_escolhido.nome} te atacou! você ficou com {personagem_escolhido.vida} de vida\n')

    def usar_consumivel(self):
         pass
    def ver_invetario(self):
         print(personagem_escolhido.inventario)
        
    def luta(self):
        Luta.escolher_personagem(Luta)
        vida_personagem = personagem_escolhido.vida
        Luta.escolher_inimigo(Luta)
        while True:
            
            input('ENTER para atacar')
            os.system('cls')
            critico = random.randint(1,20) 
            especial = random.randint(1,20)          
            time.sleep(0.5)
            if critico > 15:
                Luta.dano_critico(Luta)
                time.sleep(0.5)
            elif especial > 15:
                 Luta.especial(Luta)      
            else:
                Luta.ataque_normal(Luta)    
                time.sleep(0.5)
            Luta.ataque_inimigo(Luta)
            if inimigo_escolhido.vida <= 0:
                    print(f'{Cores.VERDE}Você Ganhou! 👌{Cores.RESET}\n')
                    time.sleep(0.5)
                    Luta.escolher_inimigo(Luta)
            if personagem_escolhido.vida <= 0:
                print(f'{Cores.VERMELHO}Você Perdeu! 😢{Cores.RESET}\n')
                time.sleep(0.5)
                Luta.escolher_personagem(Luta)
 
    def menu():
        
        input('''
RPG Resident evil

                            
ENTER para iniciar uma nova luta
''')
        os.system('cls')
        Luta.luta(Luta)
            
    
    
       
    nemesis = Inimigo('Nemesis','Lança míssil', 25, 150 , 0)
    mr_x = Inimigo('Mister X','Soco', 30, 140 , 0)
    #-
    leon_kennedy = Herois('Leon', 'Pistola',15,150, 'Desvia de ataques', 0)
    chris_redfield = Herois('Chirs', 'Sub-metralhadora',17 ,135, 'Chance de crítico aumenta', 0)
    ethan = Herois('Ethan', 'Shotgun',12, 170,'Regenera vida', 0)
    ada_wong = Herois('Ada Wong', 'Balestra' ,14 , 145,'Dano multiplicado', 0)
    hunk = Herois('Hunk', 'Metralhadora', 16, 150, 'Chance de dar um hit kill', 0)    
    jill_valentine = Herois('Jill Valentine', 'Assalto', 14, 150, 'Quanto menos vida, mais dano', 0)
    #-
    claire_redfield = Herois('Claire Redfield', 'Revolver', 15, 155, '', 0)#Veneno/Sangramento contínuo
    rebecca_chambers = Herois('Rebecca Chambers', 'Rifle', 13, 125, '', 0)    
    wesker = Herois('Wesker', 'Katana', 19, 180, '', 0)
    #-
    inimigos_1 = Inimigo('Walker','Mão',10, 60, 0)
    inimigos_2 = Inimigo('Cultista','Foice',15, 80, 0)
    inimigos_3 = Inimigo('Lobo','Mordida',17, 70, 0) 



inimigo_escolhido = Luta('a','a',0,0,'a', 0)
inimigo_aleatorio = Luta('a','a',0,0,'a', 0)
personagem_escolhido = Luta('a','a',0,0,'a', 0)
def main():
        print()
if __name__ == '__main__':
    main()  #a variavel é o 'inimigo escolhido aí é ele q é modificado na luta' pq? pq essa variavel?