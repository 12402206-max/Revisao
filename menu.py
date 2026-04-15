def exibir_detalhes(pais):
    """Formata e imprime os detalhes do país selecionado."""
    print(f"\n--- Detalhes de Viagem: {pais['pais']} ---")
    print(f"Moeda: {pais['moeda']}")
    print(f"Custo Médio Diário: R$ {pais['custo_medio_diario']:.2f}")
    print(f"Orçamento Total Estimado: R$ {pais['orcamento_total_estimado']:.2f}")
    print(f"Destinos Populares: {', '.join(pais['destinos_populares'])}")
    print("-" * 40)

def iniciar_menu(viagens):
    if not viagens:
        print("Nenhum dado disponível para exibir no menu.")
        return

    while True:
        print("\n=== Planejador de Viagens ===")
        for i, pais in enumerate(viagens):
            print(f"[{i + 1}] {pais['pais']}")
        print("[0] Sair do sistema")

        escolha = input("\nSelecione um país para ver os detalhes (ou 0 para sair): ")

        if escolha == '0':
            print("Sistema encerrado.")
            break

        try:
            indice = int(escolha) - 1
            if 0 <= indice < len(viagens):
                exibir_detalhes(viagens[indice])
            else:
                print("Opção inválida. Escolha um número da lista.")
        except ValueError:
            print("Entrada inválida. Por favor, digite apenas números.")