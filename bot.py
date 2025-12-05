\"\"\"Bot de automação simples em Python

Este script consome uma API pública de câmbio (ExchangeRate-API) e salva
os dados de cotação em um arquivo CSV com timestamp.

Você pode usar isso como exemplo de:
- automação com Python
- consumo de API
- salvamento em planilha (CSV)
\"\"\"

import csv
from datetime import datetime
import requests

API_URL = "https://open.er-api.com/v6/latest/USD"
OUTPUT_FILE = "cotacoes.csv"


def buscar_cotacoes():
    \"\"\"Busca cotações em relação ao dólar (USD).\"\"\"
    print(\"[INFO] Buscando cotações da API...\")
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    if data.get(\"result\") != \"success\":
        raise RuntimeError(\"Resposta da API não indica sucesso.\")

    rates = data.get(\"rates\", {})
    return rates


def salvar_em_csv(rates):
    \"\"\"Salva algumas cotações em um arquivo CSV.\"\"\"
    print(f\"[INFO] Salvando dados em {OUTPUT_FILE}...\")
    campos_interesse = [\"BRL\", \"EUR\", \"GBP\", \"JPY\", \"ARS\"]

    file_exists = False
    try:
        with open(OUTPUT_FILE, \"r\", encoding=\"utf-8\") as _:
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    with open(OUTPUT_FILE, \"a\", newline=\"\", encoding=\"utf-8\") as csvfile:
        fieldnames = [\"timestamp\"] + campos_interesse
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        row = {\"timestamp\": datetime.now().isoformat(timespec=\"seconds\")}
        for moeda in campos_interesse:
            row[moeda] = rates.get(moeda)

        writer.writerow(row)

    print(\"[OK] Dados salvos com sucesso.\")


def main():
    try:
        rates = buscar_cotacoes()
        salvar_em_csv(rates)
    except Exception as exc:
        print(f\"[ERRO] Não foi possível concluir a automação: {exc}\")


if __name__ == \"__main__\":
    main()
