import requests
import time
import os

def limpar_tela():
    # Limpa o terminal para dar o efeito de troca de aba
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_inicio():
    while True:
        limpar_tela()
        print("=" * 30)
        print("          Clima X         ")
        print("=" * 30)
        print("1. Clima do meu bairro/estado")
        print("2. Sair do Programa")
        print("=" * 30)
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            mostrar_aba_1()
        elif opcao == "2":
            print("\nSaindo do sistema... Até logo!")
            time.sleep(5)
            break
        else:
            input("\nOpção inválida! Pressione ENTER para tentar de novo.")

def mostrar_aba_1():
    while True:
        limpar_tela()
        print("=" * 30)
        print("          Clima X         ")
        print("=" * 30)
        print("Só colocar o nome do seu bairro/estado(evite erros de ortografia!!)")
        print("-" * 30)
        print("1. Ver meu clima")
        print("2. Voltar ao menu")
        print("=" * 30)
        
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            climax()
        elif opcao == "2":
            break
def climax():
    while True:
        limpar_tela()
        nome_cidade = input("Qual sua cidade? ")
        url_geocoding = "https://geocoding-api.open-meteo.com/v1/search"
        parametros_cidade = {
            "name": nome_cidade,
            "count": 1,
            "language": "pt"
        }
        resposta_cidade = requests.get(url_geocoding, params=parametros_cidade)

        dados_cidade = resposta_cidade.json()
        if "results" in dados_cidade:
            lat = dados_cidade['results'][0]['latitude']
            long = dados_cidade['results'][0]['longitude']
            parametros_clima = {
                "latitude": lat,
                "longitude": long,
                "current": "temperature_2m,wind_speed_10m"
                }
            url_base = "https://api.open-meteo.com/v1/forecast"
            resposta_clima = requests.get(url_base, params=parametros_clima)
            dados_clima = resposta_clima.json()
            temperatura_atual = dados_clima['current']['temperature_2m']
            velocidade_vento = dados_clima['current']['wind_speed_10m']
            print(f"\n--- Clima em {nome_cidade.title()} ---")
            print(f"Temperatura atual: {temperatura_atual}°C")
            print(f"Velocidade do vento: {velocidade_vento} km/h")
            time.sleep(10)
            break
        else:
            print("\n[Erro]: Cidade não encontrada. Verifique a grafia!")
            time.sleep(3)



# Inicia o programa pela tela principal
if __name__ == "__main__":
    mostrar_inicio()