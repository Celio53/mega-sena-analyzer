# Mega da Sorte — Analisador e Gerador Estatístico (Mega-Sena)

Script em Python que analisa a frequência histórica das dezenas da Mega-Sena e gera palpites filtrados por critérios estatísticos e de distribuição no volante — com suporte de **6 a 20 dezenas por jogo** (ideal para bolões).

> **Aviso:** Este projeto tem fins educacionais e de estudo em Python e análise de dados. Jogos de loteria são eventos aleatórios e nenhum filtro garante acertos.

## Funcionalidades

- **Análise de frequência:** lê um histórico real em CSV (`megasena.csv`, se presente na pasta) ou gera uma amostra simulada com pesos baseados em dezenas historicamente frequentes.
- **Classificação de dezenas:** identifica as 10 dezenas mais sorteadas (**quentes**) e as 10 menos sorteadas (**frias**).
- **Jogos configuráveis para bolão:** permite escolher primeiro a quantidade de dezenas por jogo (**6 a 20**) e depois quantos jogos gerar, evitando combinações repetidas no mesmo lote.
- **Geração balanceada:** escala a proporção entre dezenas quentes, frias e neutras conforme o tamanho do jogo.
- **Filtros de validação proporcionais:**
  - **Paridade:** mantém equilíbrio proporcional entre pares e ímpares (aprox. 30% a 70% de pares).
  - **Soma das dezenas:** escala a faixa esperada proporcionalmente à quantidade de dezenas (130 a 220 para jogos de 6 dezenas).
  - **Cobertura de quadrantes:** distribuição em pelo menos 3 dos 4 quadrantes do volante.
  - **Consecutivos:** limita sequências longas de números consecutivos.

## Tecnologias utilizadas

- Python 3
- [pandas](https://pandas.pydata.org/)

## Como executar localmente

1. Clone o repositório e acesse a pasta:

   ```bash
   git clone https://github.com/Celio53/mega-sena-analyzer.git
   cd mega-sena-analyzer
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Execute o script e informe a quantidade de dezenas e de jogos:

   ```bash
   python3 megadasorte.py
   ```

*(Opcional)* Para usar dados reais de concursos anteriores, coloque um arquivo `megasena.csv` na raiz do projeto com as colunas das 6 dezenas sorteadas.
