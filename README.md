# Atividade Pratica 3 - Arquitetura Multicamadas

Este repositorio contem a evolucao do MVP da livraria virtual, desenvolvido para a disciplina de Engenharia de Software. Neste exercicio, o sistema foi refatorado para uma **Arquitetura Multicamadas (N-Tier)** com 4 camadas distintas e foi adicionada uma nova funcionalidade de alto valor: o **Carrinho de Compras**.

<img width="1507" height="835" alt="image" src="https://github.com/user-attachments/assets/5bce1d56-e9de-4fb5-b89d-b4c09368afe1" /></br>


## 1. Arquitetura Multicamadas

Seguindo os conceitos apresentados em aula, o projeto evoluiu de um modelo MVC basico para uma estrutura estrita de 4 camadas. Essa separacao de responsabilidades garante um menor acoplamento, facilitando a manutencao, a testabilidade e a escalabilidade do sistema. 

O fluxo de comunicacao ocorre de fora para dentro (Apresentacao -> Aplicacao -> Negocio -> Dados), estruturado da seguinte forma:

* **Camada de Apresentacao (Views):** Responsavel exclusivamente pela interface com o usuario (UI). Recebe as interacoes e exibe os dados processados para o cliente (arquivos `.html`).
* **Camada de Aplicacao (Controllers):** Gerencia as rotas e o fluxo do software. Atua como orquestradora: recebe as requisicoes da View, repassa para a camada de Negocio e devolve a resposta adequada para a tela.
* **Camada de Negocio (Models):** Onde reside a "inteligencia" do software. Contem as regras de negocio do dominio, como as validacoes de busca e a logica de adicao de livros ao carrinho.
* **Camada de Persistencia/Dados (DB):** Responsavel exclusiva por armazenar e fornecer os dados brutos. Neste MVP, funciona como um simulador de banco de dados alocado em memoria, separando os registros de catalogo e carrinho.

## 2. Nova Feature: Carrinho de Compras

A nova funcionalidade foi escolhida com base na matriz de Esforco x Resultado definida no inicio do projeto (classificada como Alto Resultado). A implementacao ilustra perfeitamente o fluxo da arquitetura multicamadas:

1. Na **View**, o usuario clica no botao de adicionar ao carrinho.
2. O **Controller** intercepta a acao (metodo POST) e solicita o processamento.
3. O **Model** aplica a regra de negocio, localiza a obra especifica pelo titulo e executa a acao de salvar.
4. O **Database** guarda o item de forma persistida na memoria para ser exibido posteriormente na tela de checkout.

## 3. Estrutura de Pastas

A organizacao do projeto reflete exatamente as camadas da arquitetura proposta, facilitando a localizacao visual de cada componente do sistema:

<img width="561" height="472" alt="image" src="https://github.com/user-attachments/assets/bc27924f-3e6f-4597-ae39-2d58e7fd7c2a" /></br>

```text
Arquitetura_Multicamadas/
|
|-- views/             # Camada 1: Apresentacao (index.html, carrinho.html)
|-- controllers/       # Camada 2: Aplicacao (livro_controller.py)
|-- models/            # Camada 3: Negocio (livro_model.py)
|-- db/                # Camada 4: Dados/Persistencia (database.py)
|
|-- app.py             # Arquivo de inicializacao do servidor

```

## FRONT E NOVA FEATURE:

<img width="1879" height="908" alt="image" src="https://github.com/user-attachments/assets/6b8b29dd-bb7a-4355-aecc-2c29d130606b" /></br>

<img width="1895" height="903" alt="image" src="https://github.com/user-attachments/assets/79f2be0d-fd0f-4fee-97bc-f2dc87a9a9e0" /></br>

<img width="1877" height="905" alt="image" src="https://github.com/user-attachments/assets/e5eaf69e-b481-4f44-91e1-e49be2aae64f" /></br>




