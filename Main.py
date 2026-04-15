import datetime
from leitura import carregar_dados
from menu import iniciar_menu

def main():
    agora = datetime.datetime.now()
    data_hora_formatada = agora.strftime("%d/%m/%Y às %H:%M:%S")
    print(f"[*] Sistema de Viagens acessado em: {data_hora_formatada}\n")
    caminho_arquivo = 'viagens.json'
    dados_viagens = carregar_dados(caminho_arquivo)
    iniciar_menu(dados_viagens)

if __name__ == "__main__":
    main()