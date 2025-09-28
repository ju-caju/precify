def calcular_preco_unitario(produtos):
    custo_total_lote = 0.0

    for material in produtos['materiais']:
        if material ['qtd_pacote'] == 0:
          print(f"Erro: Quantidade do pacote de {material['nome']} é zero. Material ingnorado.")
          continue
        custo_usado_material = (material['preco_pacote'] / material['qtd_pacote']) * material['qtd_usada']
        custo_total_lote += custo_usado_material

    porcentagem_gastos = produtos['porcentagem_gastos']/100
    custo_gastos_invisiveis = custo_total_lote * (1 + porcentagem_gastos)

    porcentagem_lucro = produtos['porcentagem_lucro']/100
    preco_final_lote = custo_gastos_invisiveis * (1 + porcentagem_lucro)

    if produtos['rendimento_total'] == 0:
      return 0.0
    preco_final_unidade = preco_final_lote / produtos['rendimento_total']
    return preco_final_unidade


def cadastrar_produto (produtos):
    print("\n------ CADASTRAR NOVO PRODUTO ------")
    nome_produto=str (input("\nDigite o nome do produto: ")).lower().strip()
    if nome_produto == "":
        print("Nome do produto não pode ser vazio. Tente novamente.")
        return
    rendimento_total=int(input(f"Qual o rendimento total do produto {nome_produto}? "))
    unidade_rendimento=str(input("Qual a unidade de rendimento? \n(Ex.: L, KG, porções etc.) ")).lower().strip()
    
    novo_produto = {
        "nome": nome_produto,
        "rendimento_total": rendimento_total,
        "unidade_rendimento": unidade_rendimento,
        "porcentagem_gastos": 0.0,
        "porcentagem_lucro": 0.0,
        "materiais": []
    }

    while True:
        print("\n------ CADASTRANDO MATERIAIS ------")
        nome_material=str(input("Nome do material: ")).lower().strip()
        if not nome_material:
          print("\n** CADASTRO DE MATERIAIS FINALIZADO! **")
          break
        preco_material=float(input(f"Informe o preço de {nome_material}: R$ "))
        qtd_pacote=float(input("Quantidade do pacote: "))
        unidade_medida=str(input("Unidade de medida: ")).lower().strip()
        qtd_usada=float(input("Quantidade usada na receita: "))
        finalizar = str(input('Deseja continuar? (S/N) ')).upper().strip()
      
        material_adicionado = {
            "nome": nome_material,
            "preco_pacote": preco_material,
            "qtd_pacote": qtd_pacote,
            "unidade": unidade_medida,
            "qtd_usada": qtd_usada
        }    

        novo_produto["materiais"].append(material_adicionado)
        if finalizar == 'N':
            print(f"\n** CADASTRO DE MATERIAIS FINALIZADO! **")
            break
        
    print(f"\n-- Material {nome_material} adicionado ao produto {novo_produto['nome']}! --\n")
    try:
      porcentagem_gastos = float(input("Qual a porcentagens de gastos invisiveis?(Gás, água, etc.):\n"))
      porcentagem_lucro = float(input("Qual a porcentagem de lucro que deseja receber?\n"))
    except ValueError:
       print('\nErro: Porcentagens devem ser números. O produto não foi cadastrado.')

    novo_produto['porcentagem_gastos'] = porcentagem_gastos
    novo_produto["porcentagem_lucro"] = porcentagem_lucro  

    resultado_preco = calcular_preco_unitario(novo_produto)
    novo_produto['preco_final_unitario'] = resultado_preco
    produtos.append(novo_produto)

    print("\n" + "="*50)
    print(f" Produto '{novo_produto['nome']}' cadastrado com sucesso!")
    print(f" Preço de venda sugerido por {novo_produto['unidade_rendimento']}: R$ {resultado_preco:.2f}")
    print("="*50)

    salvar_dados(produtos)
    gerar_relatorio(produtos)
    

def consultar_produto(produtos):
      if not produtos:
        print("\nAVISO: A lista de produtos está vazia. Cadastre um produto primeiro.\n")
        return 
      
      produto_consultado = str(input("Qual produto você deseja consultar? ")).lower().strip()

      for produto in produtos:
         if produto['nome']==produto_consultado:
          print("\n----- PRODUTO CADASTRADO -----")
          print(f"\nNome: {produto['nome']}")
          print(f"Rendimento total: {produto['rendimento_total']}{produto['unidade_rendimento']}")
          print(f"Porcentagem de gastos invisíveis: {produto['porcentagem_gastos']}")
          print(f"Porcentagem de lucro: {produto['porcentagem_lucro']} ")
          
          for material in produto['materiais']:
              print(f"\n----- MATERIAIS CADASTRADOS DO(A) {produto['nome']} -----".upper())# troquei o .upper() de lugar
              print(f"\nNome material: {material['nome']}")
              print(f"Preço do pacote: {material['preco_pacote']}") 
              print(f"Quantidade do pacote: {material['qtd_pacote']}{material['unidade']}") #{produto['unidade']} -> {material['unidade']}
              print(f"Quantidade usada na receita: {material['qtd_usada']}{material['unidade']}")
          produto_consultado = True
          break
         
         if not produtos:
          print(f"\nAVISO: Produto com o nome '{produto_consultado}' não foi encontrado.")
          return
         

def indice_produto(produtos, nome):
    for i, produto in enumerate(produtos):
        if produto["nome"].lower() == nome.lower():
            return i
    return -1
  

def remover_produto(produtos):
  if not produtos:
    print("\nAVISO: Não há produtos cadastrados para remover.\n")
    return
  excluir = str(input('Qual produto você deseja remover? ')).lower().strip()
  indice_produto_removido = indice_produto(produtos, excluir)
  
  if indice_produto_removido != -1:
    nome_produto_lista = produtos[indice_produto_removido]['nome']
    confirmacao = str(input(f'Tem certeza que deseja remover o(a) {nome_produto_lista}? S ou N')).lower().strip()
    
    if confirmacao == 's':
      produto_removido = produtos.pop(indice_produto_removido)
      print(f"\nProduto '{produto_removido['nome']}' foi removido com sucesso!")
      salvar_dados(produtos)
      gerar_relatorio(produtos)
      return
  else: 
    print(f"\nAVISO: Produto com o nome '{excluir}' não foi encontrado.")


def salvar_dados(produtos, nome_arquivo="dados.txt"):
    if not produtos:
        print("\nAVISO: Não há produtos para gerar um relatório.")
        return
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as relatorio:
            relatorio.write("nome,preco_unitario,rendimento,unidade_rendimento,porcentagem_gastos,porcentagem_lucro,[(nome_material,qtd_pacote_material,qtd_usada_material,preco_pacote_material, unidade_material), (nome_material,qtd_pacote_material,qtd_usada_material,preco_pacote_material, unidade_material)]")
            
            for i, produto in enumerate(produtos):
                relatorio.write("\n")
                relatorio.write(f"{produto['nome']},{produto['preco_final_unitario']},{produto['rendimento_total']},{produto['unidade_rendimento']},{produto['porcentagem_gastos']},{produto['porcentagem_lucro']}")
                if produto['materiais'] != '' :
                    relatorio.write(",")
                    relatorio.write("[")
                    for i, material in enumerate(produto['materiais']):
                        if i > 0:
                            relatorio.write(",")
                        relatorio.write("(")
                        relatorio.write(f"{material['nome']},{material['qtd_pacote']},{material['qtd_usada']},{material['preco_pacote']},{material['unidade']}")
                        relatorio.write(")")
                    relatorio.write("]")
        print(f"\n Dados salvos com sucesso em '{nome_arquivo}'!")
    except Exception as erro:
        print(f"\n ERRO ao salvar dados: {erro}")


def carregar_dados(nome_arquivo="dados.txt"):
    produtos = []
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as relatorio:
            linhas = relatorio.readlines()            
            for linha in linhas[1:]:
                linha = linha.strip()
                if not linha:
                    continue
                if "[" in linha:
                    dados, materiais_str = linha.split("[", 1)
                    materiais_str = materiais_str.rstrip("]")
                else:
                    dados = linha
                    materiais_str = ""

                dados = dados.rstrip(",")
                partes = dados.split(",")

                produto = {
                    "nome": partes[0],
                    "preco_final_unitario": float(partes[1]),
                    "rendimento_total": int(partes[2]),
                    "unidade_rendimento": partes[3],
                    "porcentagem_gastos": float(partes[4]),
                    "porcentagem_lucro": float(partes[5]),
                    "materiais": []
                }

                if materiais_str:
                    materiais_str = materiais_str.strip()
                    materiais = materiais_str.split("),")

                    for mat in materiais:
                        mat = mat.strip("(), ")
                        if not mat:
                            continue
                        partes_mat = mat.split(",")
                        material = {
                            "nome": partes_mat[0],
                            "qtd_pacote": float(partes_mat[1]),
                            "qtd_usada": float(partes_mat[2]),
                            "preco_pacote": float(partes_mat[3]),
                            "unidade": partes_mat[4]
                        }
                        produto["materiais"].append(material)
                produtos.append(produto)

        print(f"\nDados carregados com sucesso de '{nome_arquivo}'!")
    except FileNotFoundError:
        print(f"\nAVISO: Arquivo '{nome_arquivo}' não encontrado. Nenhum dado carregado.")
    except Exception as erro:
        print(f"\nERRO ao carregar dados: {erro}")
    return produtos


def gerar_relatorio(produtos, nome_arquivo="relatorio_produtos.txt"):
    if not produtos:
        print("\nAVISO: Não há produtos para gerar um relatório.")
        return
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as relatorio:
            relatorio.write("========================================\n")
            relatorio.write("    Relatório de Precificação de Produtos\n")
            relatorio.write("========================================\n\n")

            for i, produto in enumerate(produtos):
                relatorio.write(f"----- PRODUTO #{i+1}: {produto['nome'].upper()} -----\n")
                
                preco_formatado = f"{produto.get('preco_final_unitario', 0.0):.2f}".replace('.', ',')
                relatorio.write(f"  - Preço de Venda Unitário: R$ {preco_formatado}\n")
                relatorio.write(f"  - Rendimento: {produto['rendimento_total']} {produto['unidade_rendimento']}\n")
                relatorio.write(f"  - Taxa de Gastos Adicionais: {produto['porcentagem_gastos']}%\n")
                relatorio.write(f"  - Margem de Lucro Aplicada: {produto['porcentagem_lucro']}%\n\n")
                
                relatorio.write("  - Materiais Utilizados e Custos:\n")
                if not produto['materiais']:
                    relatorio.write("    * Nenhum material cadastrado.\n")
                else:
                    for material in produto['materiais']:
                        custo_material = 0.0
                        if material.get('qtd_pacote', 0) > 0:
                            custo_material = (material['preco_pacote'] / material['qtd_pacote']) * material['qtd_usada']
                        custo_formatado = f"{custo_material:.2f}".replace('.', ',')
                        relatorio.write(f"    * {material['nome']} (usado {material['qtd_usada']} {material['unidade']}) - Custo: R$ {custo_formatado}\n")
                relatorio.write("\n" + "-"*40 + "\n\n")
                
        print(f"\n Relatório salvo com sucesso em '{nome_arquivo}'!")
    except Exception as erro:
        print(f"\n ERRO ao gerar o relatório: {erro}")


def gerenciar_materiais(produto):
        print("\n--- Gerenciando Materiais ---")
        if not produto['materiais']:
            print("Nenhum material cadastrado para este produto.")
        else:
            for i, material in enumerate(produto['materiais']):
                print(f"  {i+1}. {material['nome']}")
        
        menu_materiais = """
        1. Adicionar novo material
        2. Remover material existente
        0. Concluir
        -----------------------------"""
        print(menu_materiais)
        
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("ERRO: Opção inválida.")

        if opcao == 1:
            nome_material = input("Nome do novo material: ").strip().lower()
            if not nome_material:
              try:
                  preco_pacote = float(input(f"Preço do pacote de {nome_material}: R$ "))
                  qtd_pacote = float(input(f"Quantidade no pacote: "))
                  unidade = input("Unidade (g, ml, etc.): ").strip()
                  qtd_usada = float(input(f"Quantidade usada na receita: "))
                  novo_material = {"nome": nome_material, "preco_pacote": preco_pacote, "qtd_pacote": qtd_pacote, "unidade": unidade, "qtd_usada": qtd_usada}
                  produto['materiais'].append(novo_material)
                  print(f"Material '{nome_material}' adicionado.")
                  salvar_dados(produtos)
                  gerar_relatorio(produtos)
              except ValueError:
                  print("ERRO: Valores numéricos inválidos.")
        
        elif opcao == 2:
            if not produto['materiais']:
                print("Não há materiais para remover.")
            try:
                idx_remover = int(input("Digite o número do material a remover: ")) - 1
                if 0 <= idx_remover < len(produto['materiais']):
                    removido = produto['materiais'].pop(idx_remover)
                    print(f"Material '{removido['nome']}' removido.")
                    salvar_dados(produtos)
                    gerar_relatorio(produtos)
                else:
                    print("ERRO: Número inválido.")
            except ValueError:
                print("ERRO: Digite um número válido.")

        elif opcao == 0:
            print("Concluindo gerenciamento de materiais.")
            
        else:
            print("ERRO: Opção inválida.")


def atualizar_produto(produtos):
    """
    Função principal para editar um produto. Cada alteração é salva automaticamente.
    """
    print("\n------ ATUALIZAR PRODUTO ------")
    if not produtos:
        print("Nenhum produto cadastrado para atualizar."); return

    nome_para_atualizar = input("Digite o nome do produto que deseja atualizar: ").strip()
    indice = indice_produto(produtos, nome_para_atualizar)

    if indice == -1:
        print(f"AVISO: Produto com o nome '{nome_para_atualizar}' não foi encontrado."); return

    produto_a_editar = produtos[indice]
    preco_atual = f"{produto_a_editar.get('preco_final_unitario', 0.0):.2f}"
    
    menu_edicao = f"""
    --- Editando o Produto: {produto_a_editar['nome'].title()} (Preço atual: R$ {preco_atual}) ---
    1. Alterar Nome
    2. Alterar Rendimento e Unidade
    3. Alterar Percentuais (Gastos/Lucro)
    4. Gerenciar Materiais (Adicionar/Remover)
    0. Cancelar e Voltar ao Menu Principal
    ----------------------------------------------------
    """
    print(menu_edicao)
    try:
        sub_opcao = int(input("Escolha o que deseja alterar: "))
    except ValueError:
        print("ERRO: Opção inválida. Retornando ao menu principal."); return

    precisa_recalcular = False
    alteracao_feita = False

    if sub_opcao == 1:
        novo_nome = input("Digite o novo nome do produto: ").strip().lower()
        if novo_nome:
            produto_a_editar['nome'] = novo_nome
            print(" Nome alterado!")
            alteracao_feita = True
        else:
            print("ERRO: O nome не pode ser vazio.")
    
    elif sub_opcao == 2:
        try:
            novo_rendimento = int(input("Digite o novo rendimento total: "))
            nova_unidade = input("Digite a nova unidade de rendimento: ").strip()
            produto_a_editar['rendimento_total'] = novo_rendimento
            produto_a_editar['unidade_rendimento'] = nova_unidade
            precisa_recalcular = True
            alteracao_feita = True
        except ValueError:
            print("ERRO: O rendimento deve ser um número.")

    elif sub_opcao == 3:
        try:
            novos_gastos = float(input("Digite a nova porcentagem de gastos: "))
            novo_lucro = float(input("Digite a nova porcentagem de lucro: "))
            produto_a_editar['porcentagem_gastos'] = novos_gastos
            produto_a_editar['porcentagem_lucro'] = novo_lucro
            precisa_recalcular = True
            alteracao_feita = True
        except ValueError:
            print("ERRO: As porcentagens devem ser números.")
    
    elif sub_opcao == 4:
        gerenciar_materiais(produto_a_editar) 
        precisa_recalcular = True
        alteracao_feita = True

    elif sub_opcao == 0:
        print("Operação cancelada. Retornando ao menu principal.")
        return
    
    else:
        print("ERRO: Opção de edição inválida.")

    if alteracao_feita:
        if precisa_recalcular:
            preco_atualizado = calcular_preco_unitario(produto_a_editar)
            produto_a_editar['preco_final_unitario'] = preco_atualizado
            print(" Preço do produto recalculado e atualizado!")

      
        print("Salvando alterações no arquivo...")
        salvar_dados(produtos)
        gerar_relatorio(produtos)


produtos=carregar_dados()
materiais={}
opcao = -1
menu = """
==================================
Precify - Sistema de Precificação
==================================
1. Cadastrar Novo Produto
2. Consultar Todos os Produtos
3. Remover Produto
4. Atualizar Produto
0. Sair
==================================
"""

while opcao != 0:
  print(menu)
  try:
    opcao = int(input("Digite um número de 0 a 4: "))

    if opcao<0 or opcao>4:
      print("\nAVISO: OPÇÃO INVÁLIDA! Por favor, digite um número entre 0 e 4.\n")
    elif opcao == 1:
      cadastrar_produto(produtos)
    elif opcao == 2:
      consultar_produto (produtos)
    elif opcao == 3:
       remover_produto (produtos)
    elif opcao == 4:
       atualizar_produto (produtos)

  except ValueError:
     print("\nAVISO: ENTRADA INVÁLIDA! Por favor, digite apenas números.\n")
     opcao = -1