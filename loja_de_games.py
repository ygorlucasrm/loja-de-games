# Sistema de Loja de Games

jogos = [
    {
        'titulo': 'Red Dead Redemption 2',
        'genero': 'Sobrevivência, Faroeste',
        'preco': 350,
        'disponivel': True
    },
    {
        'titulo': 'Fifa 23',
        'genero': 'Futebol',
        'preco': 89.90,
        'disponivel': True
    },
    
    {
        'titulo': 'Transformice',
        'genero': 'Aventura, 3d',
        'preco': 29,
        'disponivel': False
    },
    
    {
        'titulo': 'Valorant',
        'genero': 'Tiros, Fps',
        'preco': 60,
        'disponivel': True
    },
    
    {
        'titulo': 'Gta 5',
        'genero': 'Ação, Mundo Aberto',
        'preco': 120,
        'disponivel': True
    },
    
    {
        'titulo': 'Mario',
        'genero': 'aventura, 3d',
        'preco': 40,
        'disponivel': False
    },
]

def adicionar_jogo():
    novo_jogo = input("Qual jogo deseja adicionar?\n")
    titulos =[jogo['titulo'] for jogo in jogos]
    if novo_jogo in titulos:
        print(f"{novo_jogo} já está cadastrado.")
        return
    
    novo_genero = input("Qual genero do jogo?\n")
    novo_preco = float(input("Qual novo preço do jogo?\n"))
    disponibilidade = input("O jogo está disponivel? (S/N)\n")
    
    jogos.append({
        'titulo': novo_jogo,
        'genero': novo_genero,
        'preco': novo_preco,
        'disponivel': disponibilidade.lower() == 's'
    })
    
def listar_jogos():
    for jogo in jogos:
        print(f"Título: {jogo['titulo']}")
        print(f"Genêro: {jogo['genero']}")
        print(f"Preço: R$ {jogo['preco']}")
        print(f"Disponível: {'Sim' if jogo['disponivel'] else 'Não'}")
        print('--------')

def buscar_generos():
    genero = input("Qual genero deseja escolher?\n")
    resultado = [jogo for jogo in jogos if genero.lower() in jogo['genero'].lower()]
    if not resultado:
        print("Nenhum Jogo encontrado.")
        return
    for jogo in resultado:
        print(f"- {jogo['titulo']} | R$ {jogo['preco']}")     
        
def ordenar_preco():
    ordenados = sorted(jogos, key=lambda jogo: jogo['preco'])
    for jogo in ordenados:
        print(f"R$ {jogo['preco']:.2f} - {jogo['titulo']}")

def jogos_disponiveis():
    disponivel = [jogo for jogo in jogos if jogo['disponivel']]
    for jogo in disponivel:
        print(f"- {jogo['titulo']} | R$ {jogo['preco']:.2f}")        

def resumo_loja():
    total_jogos = len(jogos)
    print(f"Quantidade total de jogos {total_jogos}")
    
    disponivel = [jogo for jogo in jogos if jogo['disponivel']]
    print(f"Quantidade de jogos Disponiveis: {len(disponivel)}")
    
    preco_medio = sum(jogo['preco'] for jogo in jogos) / total_jogos
    print(f"O preço médio dos jogos é de {preco_medio:.2f}")
    
    mais_barato = min(jogos, key=lambda jogo: jogo['preco'])
    mais_caro = max(jogos, key=lambda jogo: jogo['preco'])
    print(f"Jogo mais barato: {mais_barato['titulo']} - R$ {mais_barato['preco']:.2f}")
    print(f"Jogo mais caro: {mais_caro['titulo']} - R$ {mais_caro['preco']:.2f}")        

def menu():
    print('\n=== Loja de Games ===')
    print('1 - Adicionar jogo')
    print('2 - Listar jogos')
    print('3 - Buscar por gênero')
    print('4 - Ordenar por preço')
    print('5 - Jogos disponíveis')
    print('6 - Resumo da loja')
    print('0 - Sair')
    
while True:
    menu()
    opcao = input("Qual opção deseja escolher?\n")
    
    if opcao == '1':
        adicionar_jogo()
    elif opcao == '2':
        listar_jogos()
    elif opcao == '3':
        buscar_generos()
    elif opcao == '4':
        ordenar_preco()
    elif opcao == '5':
        jogos_disponiveis()
    elif opcao == '6':
        resumo_loja()
    elif opcao == '0':
        print("Saindo...")
        break
    else:
        print("Opção inválida")
                
            
    
    
    