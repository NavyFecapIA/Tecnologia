# Job Market Analyzer (Tech Skills)

Projeto simples e informativo em Python para analisar habilidades mais demandadas no mercado de tecnologia com base em um dataset de vagas.

## Objetivo do projeto

Mostrar, de forma amigavel para iniciantes, como usar analise de dados para responder perguntas como:

- Quais sao as skills mais pedidas?
- Quais cargos aparecem com mais frequencia?
- Quais linguagens de programacao sao mais citadas nas vagas?

## Tecnologias utilizadas

- Python 3
- Pandas
- Matplotlib

## Estrutura do projeto

```text
job-market-analyzer/
├── data/
│   └── tech_jobs_sample.csv
├── outputs/
│   ├── top_skills_bar.png
│   ├── job_roles_pie.png
│   └── language_frequency.png
├── data_loader.py
├── analysis.py
├── visualization.py
├── main.py
├── requirements.txt
└── README.md
```

## Explicacao dos modulos

### `data_loader.py`

- Carrega o dataset CSV com Pandas.
- Valida colunas obrigatorias (`job_title`, `required_skills`, `company`, `location`, `salary`).
- Limpa dados basicos:
  - remove duplicatas;
  - padroniza texto;
  - normaliza separador de skills;
  - converte salario para formato numerico.

### `analysis.py`

- Extrai e separa skills da coluna `required_skills`.
- Calcula:
  - top 10 skills mais demandadas;
  - cargos mais frequentes;
  - frequencia de linguagens de programacao;
  - insights de resumo (total de vagas, skill principal, cargo principal, salario medio).

### `visualization.py`

- Gera os graficos em `outputs/`:
  - **bar chart** das skills mais demandadas;
  - **pie chart** de distribuicao dos cargos;
  - grafico de frequencia de linguagens.

### `main.py`

- Orquestra o fluxo completo:
  1. carregar dados;
  2. limpar dados;
  3. analisar dados;
  4. imprimir insights no terminal;
  5. gerar graficos.

## Insights descobertos com o dataset de exemplo

Ao executar o projeto com o dataset amostral (`40` vagas):

- Skill mais demandada: **Python** (`19` mencoes)
- Segunda skill mais demandada: **SQL** (`17` mencoes)
- Cargo mais comum: **Backend Developer** (`4` vagas)
- Salario medio da amostra: **R$ 11.035,00**
- Linguagens mais citadas:
  - Python (`19`)
  - SQL (`17`)
  - JavaScript (`4`)
  - TypeScript (`2`)
  - C# (`2`)

## Como executar

### 1) Entrar na pasta do projeto

```bash
cd job-market-analyzer
```

### 2) Criar e ativar ambiente virtual (opcional, recomendado)

No Windows (PowerShell):

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4) Executar a analise

```bash
python main.py
```

## Saidas esperadas

- Tabelas com estatisticas no terminal.
- Imagens salvas em `outputs/`:
  - `top_skills_bar.png`
  - `job_roles_pie.png`
  - `language_frequency.png`

## Possiveis melhorias futuras

- Usar dataset real de APIs de vagas.
- Adicionar filtro por localidade e faixa salarial.
- Criar dashboard interativo com Plotly.
- Exportar resultados para Excel/CSV automaticamente.
