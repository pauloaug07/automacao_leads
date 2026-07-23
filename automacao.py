import pandas as pd
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, PatternFill, Alignment
import os


# Função que formata a planilha final (Largura de colunas e estilização)
def formatar_planilha(worksheet):

    # Formatação do cabeçalho
    cor_fundo = PatternFill(
        fill_type="solid",
        fgColor="1F4E78"
    )
    fonte = Font(
        bold=True,
        color="FFFFFF"
    )
    alinhamento = Alignment(
        horizontal="center",
        vertical="center"
    )

    for celula in worksheet[1]:
        celula.fill = cor_fundo
        celula.font = fonte
        celula.alignment = alinhamento

    # Ajuste automático das colunas
    for coluna in worksheet.columns:
        maior_tamanho = 0
        letra = get_column_letter(coluna[0].column)

        for celula in coluna:
            if celula.value is not None:
                tamanho = len(str(celula.value))
                if tamanho > maior_tamanho:
                    maior_tamanho = tamanho

        worksheet.column_dimensions[letra].width = maior_tamanho + 3


# Função que executa a automação
def executar_automacao(planilhas):

    # Leitura das planilhas
    dataframes = []
    for arquivo in planilhas:
        df = pd.read_excel(arquivo)
        dataframes.append(df)

    # Agrupamento/consolidação de dados
    consolidado = pd.concat(dataframes, ignore_index=True)

    # Geração de resumos por cidade e data
    resumo_cidade_data = (
        consolidado
        .groupby(["Cidade", "Data de geração"])
        .size()
        .reset_index(name="Quantidade")
        .sort_values(
            ["Cidade", "Data de geração"]
        )
    )
    
    resumo_regiao = (
        consolidado
        .groupby("Cidade")
        .size()
        .reset_index(name="Quantidade")
        .sort_values("Quantidade", ascending=False)
    )

    resumo_data = (
        consolidado
        .groupby("Data de geração")
        .size()
        .reset_index(name="Quantidade")
        .sort_values("Data de geração")
    )

    resumo_canal = (
        consolidado
        .groupby("Canal")
        .size()
        .reset_index(name="Quantidade")
        .sort_values("Quantidade", ascending=False)
    )

    # Formatação de data
    consolidado["Data de geração"] = pd.to_datetime(
        consolidado["Data de geração"]
    ).dt.strftime("%d/%m/%Y")

    resumo_data["Data de geração"] = pd.to_datetime(
        resumo_data["Data de geração"]
    ).dt.strftime("%d/%m/%Y")

    resumo_cidade_data["Data de geração"] = pd.to_datetime(
        resumo_cidade_data["Data de geração"]
    ).dt.strftime("%d/%m/%Y")

    os.makedirs("saida", exist_ok=True)

    # Salvamento da planilha
    caminho_saida = "saida/Consolidado.xlsx"

    with pd.ExcelWriter(caminho_saida, engine="openpyxl") as writer:

        consolidado.to_excel(
            writer,
            sheet_name="Leads consolidados",
            index=False
        )

        resumo_cidade_data.to_excel(
            writer,
            sheet_name="Resumo cidade e data",
            index=False
        )

        resumo_regiao.to_excel(
            writer,
            sheet_name="Resumo por cidade",
            index=False
        )

        resumo_data.to_excel(
            writer,
            sheet_name="Resumo por data",
            index=False
        )

        resumo_canal.to_excel(
            writer,
            sheet_name="Resumo por canal",
            index=False
        )

        for aba in writer.sheets.values():
            formatar_planilha(aba)

    # Geração do email de resumo diário
    resumo_email = gerar_resumo_email(
        consolidado,
        resumo_cidade_data,
        resumo_regiao,
        resumo_data,
        resumo_canal
    )

    with open("saida/Resumo_Email.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(resumo_email)

    print("\n")
    print(resumo_email)

    print("\nProcesso concluído com sucesso!")

    return caminho_saida


# Função que gera o texto do email de resumo diário
def gerar_resumo_email(consolidado, resumo_cidade_data, resumo_regiao, resumo_data, resumo_canal):
    mensagem = f"""RELATÓRIO DIÁRIO DE LEADS

Total de Leads: {len(consolidado)}

Leads por cidade e data
{resumo_cidade_data.to_string(index=False)}

Leads por cidade
{resumo_regiao.to_string(index=False)}

Leads por data
{resumo_data.to_string(index=False)}

Leads por canal
{resumo_canal.to_string(index=False)}

Este relatório foi gerado automaticamente.
"""
    return mensagem