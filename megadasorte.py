#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import random
import os
import pandas as pd

QUADRANTES = {
    1: {1, 2, 3, 4, 5, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25},
    2: {6, 7, 8, 9, 10, 16, 17, 18, 19, 20, 26, 27, 28, 29, 30},
    3: {31, 32, 33, 34, 35, 41, 42, 43, 44, 45, 51, 52, 53, 54, 55},
    4: {36, 37, 38, 39, 40, 46, 47, 48, 49, 50, 56, 57, 58, 59, 60}
}


def obter_quadrante(numero):
    for q_id, conjunto in QUADRANTES.items():
        if numero in conjunto:
            return q_id
    return None


def validar_paridade(jogo):
    qtd = len(jogo)
    pares = sum(1 for n in jogo if n % 2 == 0)
    min_pares = max(1, round(qtd * 0.3))
    max_pares = min(qtd - 1, round(qtd * 0.7))
    return min_pares <= pares <= max_pares


def validar_soma(jogo):
    qtd = len(jogo)
    min_soma = round(130 * qtd / 6)
    max_soma = round(220 * qtd / 6)
    return min_soma <= sum(jogo) <= max_soma


def validar_quadrantes(jogo):
    quadrantes_presentes = set(obter_quadrante(n) for n in jogo)
    return len(quadrantes_presentes) >= 3


def validar_consecutivos(jogo):
    jogo_ord = sorted(jogo)
    limite = 3 if len(jogo) < 12 else 4
    sequencia = 1
    for i in range(len(jogo_ord) - 1):
        if jogo_ord[i + 1] == jogo_ord[i] + 1:
            sequencia += 1
            if sequencia >= limite:
                return False
        else:
            sequencia = 1
    return True


def jogo_valido(jogo):
    return (
        validar_paridade(jogo)
        and validar_soma(jogo)
        and validar_quadrantes(jogo)
        and validar_consecutivos(jogo)
    )


def carregar_dados(caminho_csv="megasena.csv"):
    if os.path.exists(caminho_csv):
        print(f"[*] Carregando histórico real do arquivo '{caminho_csv}'...")
        df = pd.read_csv(caminho_csv)
        colunas_bolas = [
            c for c in df.columns
            if 'bola' in c.lower() or 'dezena' in c.lower() or c.lower().startswith('b')
        ]
        if len(colunas_bolas) < 6:
            colunas_bolas = df.select_dtypes(include=['int', 'float']).columns[-6:]
        dezenas = df[colunas_bolas].values.ravel()
        return pd.Series(dezenas).value_counts()
    else:
        print(f"[!] Arquivo '{caminho_csv}' não encontrado.")
        print("[!] Gerando estatísticas baseadas nos históricos conhecidos da Caixa...")
        pesos_historicos = [
            1.2 if i in {10, 53, 37, 5, 27, 32, 38, 34, 33, 42} else 1.0
            for i in range(1, 61)
        ]
        sorteios_simulados = []
        for _ in range(500):
            sorteio = sorted(random.choices(range(1, 61), weights=pesos_historicos, k=6))
            while len(set(sorteio)) < 6:
                sorteio = sorted(random.choices(range(1, 61), weights=pesos_historicos, k=6))
            sorteios_simulados.extend(sorteio)
        return pd.Series(sorteios_simulados).value_counts()


def analisar_estatisticas(frequencia):
    print("\n" + "=" * 55)
    print("      RELATÓRIO DE DEZENAS HISTÓRICAS (MEGA-SENA)")
    print("=" * 55)

    top_quentes = frequencia.head(10).index.astype(int).tolist()
    print("\nTOP 10 Dezenas mais sorteadas (Quentes):")
    for dezena in top_quentes:
        print(f"  - Dezena {dezena:02d}: {frequencia[dezena]} vezes")

    top_frias = frequencia.tail(10).index.astype(int).tolist()
    print("\nTOP 10 Dezenas menos sorteadas (Frias):")
    for dezena in top_frias:
        print(f"  - Dezena {dezena:02d}: {frequencia[dezena]} vezes")

    print("=" * 55)
    return top_quentes, top_frias


def gerar_jogo_estrategico(top_quentes, top_frias, qtd_dezenas=6, max_tentativas=5000):
    qtd_quentes = min(len(top_quentes), max(2, round(qtd_dezenas / 3)))
    qtd_frias_alvo = max(1, round(qtd_dezenas / 6))

    for _ in range(max_tentativas):
        p_quentes = random.sample(top_quentes, qtd_quentes)
        frias_disponiveis = [n for n in top_frias if n not in p_quentes]
        qtd_frias = min(len(frias_disponiveis), qtd_frias_alvo)
        p_frias = random.sample(frias_disponiveis, qtd_frias)

        usados = set(p_quentes + p_frias)
        qtd_neutras = qtd_dezenas - len(usados)
        p_neutras = random.sample([n for n in range(1, 61) if n not in usados], qtd_neutras)

        jogo = sorted(p_quentes + p_frias + p_neutras)

        if jogo_valido(jogo):
            return jogo, sorted(p_quentes), sorted(p_frias), sorted(p_neutras)

    # Fallback caso o limite de tentativas seja atingido
    return jogo, sorted(p_quentes), sorted(p_frias), sorted(p_neutras)


def ler_inteiro(mensagem, padrao, minimo, maximo=None):
    while True:
        valor_input = input(mensagem).strip()
        if not valor_input:
            return padrao
        if valor_input.isdigit():
            valor = int(valor_input)
            if valor >= minimo and (maximo is None or valor <= maximo):
                return valor
        if maximo is not None:
            print(f"[!] Digite um número inteiro entre {minimo} e {maximo}.")
        else:
            print(f"[!] Digite um número inteiro maior ou igual a {minimo}.")


def main():
    frequencia = carregar_dados("megasena.csv")
    top_quentes, top_frias = analisar_estatisticas(frequencia)

    qtd_dezenas = ler_inteiro(
        "\nQuantas dezenas por jogo deseja marcar (6 a 20)? [Padrão: 6]: ",
        padrao=6,
        minimo=6,
        maximo=20,
    )
    qtd_jogos = ler_inteiro(
        "Quantos jogos (palpites) você deseja gerar? [Padrão: 5]: ",
        padrao=5,
        minimo=1,
    )

    print(f"\nGerando {qtd_jogos} jogo(s) de {qtd_dezenas} dezenas com filtros ativados...\n")

    jogos_gerados = set()
    for i in range(1, qtd_jogos + 1):
        for _ in range(50):
            jogo, quentes, frias, neutras = gerar_jogo_estrategico(
                top_quentes, top_frias, qtd_dezenas=qtd_dezenas
            )
            chave_jogo = tuple(jogo)
            if chave_jogo not in jogos_gerados:
                jogos_gerados.add(chave_jogo)
                break

        pares = sum(1 for n in jogo if n % 2 == 0)
        impares = len(jogo) - pares
        soma = sum(jogo)
        quadrantes = len(set(obter_quadrante(n) for n in jogo))

        print(f"📌 Jogo {i:02d} ({len(jogo)} dezenas): {jogo}")
        print(f"   ├─ Análise: {pares} Pares / {impares} Ímpares | Soma = {soma} | {quadrantes} Quadrantes cobertos")
        print(f"   └─ Composição: Quentes={quentes} | Frias={frias} | Neutras={neutras}")
        print("-" * 55)


if __name__ == "__main__":
    main()
