#!/usr/bin/env python3
"""Monta o pacote de revisão cruzada de um dia do Menu da Transformação.

Uso, na pasta do repositório:

    python revisao/montar-pacote.py sexta

Cria revisao/rodada-NN-<dia>/ com as cinco peças em texto, sem as notas
para o autor (comentários HTML), e o COLAR-NA-IA.txt, que é o prompt de
revisao/PROMPT-REVISAO.md preenchido para o dia.

Se a pasta da rodada já tiver RESPOSTA.md, o script não mexe nela: as peças
são a foto do que foi revisado. Para montar de novo assim mesmo, use --forcar.
"""
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAPITULOS = RAIZ / "capitulos"
REVISAO = RAIZ / "revisao"

# A ordem das rodadas segue o ciclo do livro a partir da Sexta.
# chave: (rodada, prefixo dos arquivos do dia, nome do dia, o que é a peça 3)
DIAS = {
    "sexta": ("01", "03", "Sexta-feira (Risoto de Cogumelos)",
              "o capítulo 3 e o Apêndice 3, a ficha técnica do dia"),
    "sabado": ("02", "04", "Sábado (Macarronada da Mama) e a noite de sábado",
               "o capítulo 4, o Apêndice 4 (a ficha técnica do dia) e a ficha extra do Sábado (o Jejum, da noite de sábado à noite de domingo)"),
    "domingo": ("03", "05", "Domingo (Lasanha)",
                "o capítulo 5 e o Apêndice 5, a ficha técnica do dia"),
    "segunda": ("04", "06", "Segunda-feira (A Marmita)",
                "o capítulo 6 e o Apêndice 6, a ficha técnica do dia"),
    "terca": ("05", "07", "Terça-feira (Hambúrguer a Quatro Mãos)",
              "o capítulo 7 e o Apêndice 7, a ficha técnica do dia"),
    "quarta": ("06", "01", "Quarta-feira (Tutu à Mineira)",
               "o capítulo 1 e o Apêndice 1, a ficha técnica do dia"),
    "quinta": ("07", "02", "Quinta-feira (Bauru de Frango)",
               "o capítulo 2, o Apêndice 2 (a ficha técnica do dia) e a ficha extra da Quinta (Cuide da Cabeça)"),
}


def sem_acento(texto):
    nfkd = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in nfkd if not unicodedata.combining(c)).lower().strip()


def limpo(caminho):
    """Texto do arquivo sem os comentários HTML (as notas para o autor)."""
    texto = caminho.read_text(encoding="utf-8")
    texto = re.sub(r"<!--.*?-->", "", texto, flags=re.S)
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    return texto.strip() + "\n"


def peca(numero, titulo, arquivos):
    cabecalho = (
        f"MENU DA TRANSFORMAÇÃO · Fonte {numero} de 5 · {titulo}\n"
        f"(arquivos: {', '.join(a.name for a in arquivos)})\n\n"
    )
    return cabecalho + "\n\n".join(limpo(a) for a in arquivos)


def main(argumentos):
    forcar = "--forcar" in argumentos
    resto = [a for a in argumentos if a != "--forcar"]
    if len(resto) != 1 or sem_acento(resto[0]) not in DIAS:
        print("Uso: python revisao/montar-pacote.py <dia> [--forcar]")
        print("Dias, na ordem das rodadas: " + ", ".join(DIAS))
        return 1

    chave = sem_acento(resto[0])
    rodada, prefixo, nome, descricao = DIAS[chave]
    destino = REVISAO / f"rodada-{rodada}-{chave}"

    if (destino / "RESPOSTA.md").exists() and not forcar:
        print(f"A rodada {rodada} já tem RESPOSTA.md; nada foi alterado.")
        print("Para montar de novo assim mesmo: acrescente --forcar.")
        return 1

    arquivos_do_dia = sorted(CAPITULOS.glob(f"{prefixo}-*.md")) + sorted(
        p for p in CAPITULOS.glob(f"{prefixo}[a-z]-*.md")
    )
    if not arquivos_do_dia:
        print(f"Nenhum arquivo encontrado para {prefixo}-*.md em capitulos/.")
        return 1

    destino.mkdir(parents=True, exist_ok=True)
    saidas = {
        "1-cardapio.txt": peca(1, "Cardápio (sumário)", [CAPITULOS / "00-cardapio.md"]),
        "2-prologo-e-introducao.txt": peca(
            2, "Prólogo e Introdução", [CAPITULOS / "00-prologo-e-introducao.md"]
        ),
        f"3-{chave}.txt": peca(3, nome, arquivos_do_dia),
        "4-conclusao.txt": peca(4, "Conclusão", [CAPITULOS / "08-conclusao-e-finais.md"]),
        "5-pos-conclusao.txt": peca(
            5, "Pós-Conclusão (o pedido da IAí Chef)", [CAPITULOS / "08c-pos-conclusao-iai-chef.md"]
        ),
    }
    for nome_arquivo, texto in saidas.items():
        (destino / nome_arquivo).write_text(texto, encoding="utf-8")

    prompt = (REVISAO / "PROMPT-REVISAO.md").read_text(encoding="utf-8")
    prompt = prompt.replace("{{DIA}}", nome).replace("{{PECA3}}", descricao)
    (destino / "COLAR-NA-IA.txt").write_text(prompt, encoding="utf-8")

    print(f"Rodada {rodada} ({nome}) montada em {destino}")
    for nome_arquivo in list(saidas) + ["COLAR-NA-IA.txt"]:
        print(f"  {nome_arquivo}")
    print("Suba as cinco fontes na IA revisora e cole o COLAR-NA-IA.txt.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
