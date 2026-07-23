# Challenge Zubale - Automação e Organização de Leads

## Sobre o projeto

Este projeto foi desenvolvido como solução para o Challenge da Zubale, com o objetivo de criar uma automação capaz de consolidar dados de leads provenientes de diferentes fontes, organizar as informações e gerar relatórios para facilitar a análise dos dados.

A solução foi desenvolvida em Python e conta com uma interface gráfica simples, permitindo que o usuário selecione diferentes planilhas de entrada e execute todo o processo de consolidação automaticamente.

---

## Objetivos

- Consolidar leads provenientes de diferentes planilhas;
- Organizar os dados em uma única base;
- Gerar análises por cidade, data, cidade e data e canal de origem;
- Automatizar a criação de relatórios;
- Reduzir processos manuais de organização de dados.

---

## Tecnologias utilizadas

- **Python** - desenvolvimento da automação;
- **Pandas** - leitura, manipulação e consolidação dos dados;
- **OpenPyXL** - criação e formatação das planilhas Excel;
- **CustomTkinter** - desenvolvimento da interface gráfica.

---

## Funcionamento

O fluxo da aplicação funciona da seguinte forma:

1. O usuário seleciona uma ou mais planilhas contendo os dados dos leads;
2. A aplicação realiza a leitura dos arquivos selecionados;
3. Os dados são consolidados em uma única base;
4. São gerados resumos analíticos:
   - Leads por cidade;
   - Leads por data;
   - Leads por cidade e data;
   - Leads por canal de origem;
5. Uma nova planilha Excel formatada é criada automaticamente;
6. Um resumo diário é gerado simulando o conteúdo de um e-mail de acompanhamento.

---

## Exemplo de saída

A aplicação gera uma planilha Excel contendo:

- **Leads consolidados**
- **Resumo por cidade**
- **Resumo por data**
- **Resumo cidade e data**
- **Resumo por canal**

Além disso, é criado um arquivo de texto contendo um resumo diário dos principais dados.

---

## Estrutura do projeto

```text
automacao_leads/
│
├── app.py                    # Interface gráfica da aplicação
├── automacao.py              # Lógica de consolidação e análise dos dados
├── requirements.txt          # Dependências do projeto
├── README.md
│
├── entrada/
│   ├── Planilha_Entrada_1.xlsx
│   ├── Planilha_Entrada_2.xlsx
│   └── Planilha_Entrada_3.xlsx
│
└── saida/
    ├── Consolidado.xlsx
    └── Resumo_Email.txt
```

---

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/pauloaug07/automacao_leads.git
```

### 2. Acesse a pasta do projeto

```bash
cd automacao_leads
```

### 3. (Opcional) Crie um ambiente virtual

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
python app.py
```

Após iniciar a aplicação, basta selecionar as planilhas desejadas e executar a automação.