import random
import time
import matplotlib.pyplot as plt

#-------------------
# Criação de Listas
#-------------------
def criar_listas():
    lista_1 = random.sample(range(1, 100), 10)
    lista_2 = random.sample(range(1, 1000), 100) 
    lista_3 = random.sample(range(1, 10000), 1000)
    lista_4 = random.sample(range(1, 100000), 10000)
    lista_5 = random.sample(range(1, 1000000), 100000)
    return lista_1, lista_2, lista_3, lista_4, lista_5

lista_1, lista_2, lista_3, lista_4, lista_5 = criar_listas()

def lista_geral():
    return [lista_1, lista_2, lista_3, lista_4, lista_5]

#-------------------
# Busca Sequencial
#-------------------
def busca_sequencial(lista, valor):    
    indice = 0

    while indice < len(lista):
        if lista[indice] == valor:
            return f"O valor {valor} está no índice {indice}"
        indice += 1 # Incremento

    return f"O valor {valor} não foi encontrado na lista."

#-------------------
# Busca Binária
#-------------------
def busca_binaria(lista, valor, inicio, fim):
    if inicio > fim:
        return f"O valor {valor} não foi encontrado na lista."

    meio = (inicio + fim) // 2

    if lista[meio] == valor:
        return f"O valor {valor} está no índice {meio} (lista ordenada). "
    elif valor < lista[meio]:
        return busca_binaria(lista, valor, inicio, meio - 1)
    else:
        return busca_binaria(lista, valor, meio + 1, fim)
    

nomes_listas = ["Lista 1", "Lista 2", "Lista 3", "Lista 4", "Lista 5"] 

tamanhos = [10, 100, 1000, 10000, 100000]
tempo_bin= []
tempo_seq = []

for i, lista in enumerate(lista_geral()):
    print(f"\n----------{nomes_listas[i]} ({len(lista)} elementos) ----------")
    valor_busca = int(input("Digite um valor para buscar: "))

#--------------------
# Busca Sequencial
#--------------------
    print(f"Buscando resultado para {valor_busca}:")
    inicio = time.time()
    resultado_sequencial = busca_sequencial(lista, valor_busca)
    fim = time.time()
    tempo_sequencial = fim - inicio
    print(f"\nBusca Sequencial: {resultado_sequencial}")
    print(f"Tempo de execução da busca sequencial: {tempo_sequencial:.6f} segundos")
    tempo_seq.append(tempo_sequencial)

#--------------------
# Busca Binária
#--------------------
    lista_ordenada = sorted(lista) 
    inicio = time.time()
    resultado_binaria = busca_binaria(lista_ordenada, valor_busca, 0, len(lista_ordenada) - 1)
    fim = time.time()
    tempo_binario = fim - inicio
    print(f"\nBusca Binária: {resultado_binaria}")
    print(f"Tempo de execução da busca binária: {tempo_binario:.6f} segundos")
    tempo_bin.append(tempo_binario)

#--------------------
# Gráfico de Comparação
#--------------------
plt.plot(tamanhos, tempo_seq, label='Busca Sequencial', marker='o')
plt.plot(tamanhos, tempo_bin, label='Busca Binária', marker='o')

plt.title('Comparação de Tempo de Execução: Busca Sequencial vs Busca Binária')
plt.xlabel('Tamanho da Lista')
plt.ylabel('Tempo de Execução (segundos)')  
plt.legend()
plt.grid()
plt.show()