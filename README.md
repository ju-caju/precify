# 💰 Precify — Sistema de Precificação de Produtos

Um sistema simples e funcional para **calcular o preço de venda unitário de produtos** com base no custo dos materiais utilizados, porcentagem de gastos adicionais (como gás e água) e margem de lucro desejada.

## 📋 Descrição

O **Precify** foi desenvolvido para ajudar pequenos produtores, cozinheiros(as), confeiteiros(as) e artesãos a calcular com precisão o valor ideal de venda de seus produtos.

Ele permite:

* Cadastrar produtos e seus materiais.
* Definir rendimento e unidade de medida.
* Aplicar percentuais de gastos adicionais e lucro.
* Calcular automaticamente o preço por unidade.
* Gerenciar e atualizar produtos e materiais.
* Salvar e carregar os dados de forma persistente.
* Gerar relatórios em arquivos `.txt`.

---

## 🚀 Funcionalidades

* ✅ Cadastrar novos produtos com materiais utilizados.
* ✅ Calcular o preço de venda com base no custo e nas margens.
* ✅ Consultar detalhes dos produtos cadastrados.
* ✅ Atualizar produtos (nome, rendimento, materiais, etc).
* ✅ Remover produtos.
* ✅ Adicionar/remover materiais após o cadastro.
* ✅ Salvar dados automaticamente em um arquivo (`dados.txt`).
* ✅ Gerar relatórios de todos os produtos (`relatorio_produtos.txt`).

---

## 🧾 Estrutura do Produto

Cada produto é representado por um dicionário com os seguintes campos:

```python
{
  "nome": "bolo de chocolate",
  "rendimento_total": 10,
  "unidade_rendimento": "porções",
  "porcentagem_gastos": 10.0,
  "porcentagem_lucro": 30.0,
  "materiais": [
      {
          "nome": "farinha",
          "preco_pacote": 5.0,
          "qtd_pacote": 1000,
          "qtd_usada": 200,
          "unidade": "g"
      },
      ...
  ],
  "preco_final_unitario": 3.45
}
```

---

## 💡 Cálculo do Preço Unitário

O preço por unidade do produto é calculado com base em:

```
Custo total dos materiais usados
+ Gastos invisíveis (%)
+ Margem de lucro (%)
--------------------------------------
= Preço de venda por unidade
```

Se o rendimento for 0, o valor final será `0.0` para evitar divisões por zero.

---

## 📁 Arquivos Gerados

* `dados.txt`: Armazena todos os produtos e seus materiais (estrutura em CSV-like).
* `relatorio_produtos.txt`: Gera um relatório legível com todos os produtos e custos detalhados.

---

## 🛠️ Como Usar

1. **Execute o script**:

   ```bash
   python nome_do_arquivo.py
   ```

2. **Escolha uma das opções do menu**:

   ```
   1. Cadastrar Novo Produto
   2. Consultar Todos os Produtos
   3. Remover Produto
   4. Atualizar Produto
   0. Sair
   ```

3. **Siga as instruções interativas** para preencher os dados corretamente.

---

## 🧪 Exemplo de Uso

```
Produto: brownie
Rendimento: 12 porções
Gastos adicionais: 15%
Lucro desejado: 30%

Materiais:
- chocolate (R$ 20,00 por 1kg, usa 200g)
- farinha (R$ 5,00 por 1kg, usa 150g)
- ovos (R$ 12,00 por 12 unid., usa 3)

-> Preço final sugerido: R$ 4,52 por porção
```

---

## 🧩 Dependências

Nenhuma biblioteca externa é necessária. O sistema foi desenvolvido apenas com **Python puro**.

---

## 📌 Observações

* O sistema trata erros comuns de entrada, como valores inválidos ou campos vazios.
* Dados persistem entre execuções, graças ao carregamento e salvamento automático.
* Os arquivos de dados e relatórios são gerados no mesmo diretório do script.

---

## 🧑‍💻 Autor

Desenvolvido por **ju-caju** — se quiser melhorar o projeto, fique à vontade para fazer um fork ou sugestões!

