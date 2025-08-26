import random
import json
import os

# Função para exibir as regras do jogo
def regras():
    print("=== JOGO DE ADIVINHAÇÃO ===")
    print("Você terá que adivinhar um número de 1 a 20")
    print("Você tem no máximo 10 tentativas")
    print("A partir da 5ª tentativa, você receberá dicas!")
    print("--------------------------------------------")

# Função para carregar o ranking de um arquivo
def carregar_ranking():
    if os.path.exists("ranking.json"):
        try:
            with open("ranking.json", "r") as arquivo:
                return json.load(arquivo)
        except:
            return []
    return []

# Função para salvar o ranking em um arquivo
def salvar_ranking(ranking):
    with open("ranking.json", "w") as arquivo:
        json.dump(ranking, arquivo)

# Função para exibir o ranking
def exibir_ranking(ranking):
    print("\n=== RANKING DOS MELHORES JOGADORES ===")
    if not ranking:
        print("Ainda não há jogadores no ranking!")
        return #Pra que
    
    # Ordenar ranking pelo número de tentativas (menor primeiro)
    ranking_ordenado = sorted(ranking, key=lambda x: x['tentativas'])
    
    for i, jogador in enumerate(ranking_ordenado[:5], 1):  # Mostrar apenas os 5 melhores
        print(f"{i}º - {jogador['nome']}: {jogador['tentativas']} tentativas")

# Função para dar dicas a partir da 5ª tentativa
def dar_dica(tentativa, numero_secreto, palpite):
    if tentativa >= 5:
        if palpite < numero_secreto:
            print("Dica: O número é MAIOR que o seu palpite")
        else:
            print("Dica: O número é MENOR que o seu palpite")
        
        # Dica adicional na 7ª tentativa
        if tentativa >= 7:
            if numero_secreto % 2 == 0:
                print("Dica: O número é PAR")
            else:
                print("Dica: O número é ÍMPAR")
        
        # Dica adicional na 9ª tentativa
        if tentativa >= 9:
            diferenca = abs(numero_secreto - palpite)
            if diferenca > 20:
                print("Dica: Você está MUITO LONGE do número")
            elif diferenca > 10:
                print("Dica: Você está LONGE do número")
            elif diferenca > 5:
                print("Dica: Você está PERTO do número")
            else:
                print("Dica: Você está MUITO PERTO do número")

# Função principal do jogo
def jogo_adivinhacao():
    numero_secreto = random.randint(1, 20)
    tentativas = 0
    palpites = []  # Lista para armazenar todos os palpites
    
    print(f"\nNúmero secreto gerado! Boa sorte!")
    
    while tentativas < 10:
        try:
            palpite = int(input('\nInforme um número entre 1 e 20: '))
            
            if palpite < 1 or palpite > 50:
                print("Por favor, digite um número entre 1 e 20.")
                continue
                
            tentativas += 1
            palpites.append(palpite)
            
            if palpite == numero_secreto:
                print(f'\nPARABÉNS! Você acertou o número secreto em {tentativas} tentativas!')
                print(f'Seus palpites: {palpites}')
                
                # Adicionar ao ranking
                nome = input("Digite seu nome para o ranking: ")
                ranking = carregar_ranking()
                ranking.append({"nome": nome, "tentativas": tentativas})
                salvar_ranking(ranking)
                
                return
            
            else:
                print('Tente novamente')
                dar_dica(tentativas, numero_secreto, palpite)
                
        except ValueError:
            print("Por favor, digite um número válido.")
    
    print(f'\nVocê perdeu! O número secreto era {numero_secreto}')
    print(f'Seus palpites: {palpites}')

# Função principal do programa
def main():
    while True:
        regras()
        ranking = carregar_ranking()
        exibir_ranking(ranking)
        
        print("\n1 - Jogar")
        print("2 - Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            jogo_adivinhacao()
        elif opcao == "2":
            print("Obrigado por jogar! Até a próxima!")
            break
        else:
            print("Opção inválida! Tente novamente.")
        
        input("\nPressione Enter para continuar...")
        os.system('cls' if os.name == 'nt' else 'clear')  # Limpar a tela

# Executar o programa
main()