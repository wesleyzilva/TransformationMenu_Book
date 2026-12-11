#!/usr/bin/env python3
"""Exporta as cinco fontes em uma nova versão, sem regravar pacotes anteriores.

Uso: python revisao/montar-pacote.py <dia>. Requer Python 3.10 ou posterior.
O processo e o estado ficam em LEIA-ME.md e ESTADO.json.
"""
import re
import hashlib
import json
import subprocess
from datetime import datetime, timezone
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
                "o capítulo 5, o Apêndice 5 (a ficha técnica do dia) e a ficha extra do Domingo (Quero Ser Como Meus Filhos)"),
    "segunda": ("04", "06", "Segunda-feira (A Marmita)",
                "o capítulo 6, o Apêndice 6 (a ficha técnica do dia) e a ficha extra da Segunda (A Lousa da Família)"),
    "terca": ("05", "07", "Terça-feira (Hambúrguer a Quatro Mãos)",
              "o capítulo 7, o Apêndice 7 (a ficha técnica do dia) e a ficha extra da Terça (Mudança)"),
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



def texto(caminho):
    return caminho.read_text(encoding="utf-8")


def resumo(conteudo):
    normalizado = conteudo.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(normalizado.encode("utf-8")).hexdigest()


def json_texto(dados):
    return json.dumps(dados, ensure_ascii=False, indent=2) + "\n"


def seguro(base, relativo):
    if not isinstance(relativo, str) or not relativo or Path(relativo).is_absolute():
        raise ValueError(f"Caminho relativo inválido: {relativo!r}")
    destino = (base / relativo).resolve()
    if not destino.is_relative_to(base.resolve()):
        raise ValueError(f"Caminho fora da pasta permitida: {relativo}")
    return destino


def ler_estado(raiz):
    estado = json.loads(texto(raiz / "revisao/ESTADO.json"))
    dia = estado["dia"]
    if estado.get("versao_processo") != 1 or dia not in DIAS:
        raise ValueError("Versão de processo ou dia inválido no estado.")
    if estado["rodada_ativa"] != f"rodada-{DIAS[dia][0]}-{dia}":
        raise ValueError("Dia e rodada ativa não correspondem.")
    for campo in ("pacote_atual", "resposta", "volta"):
        if estado.get(campo) is not None:
            seguro(raiz / "revisao", estado[campo])
    return estado


def fontes(raiz, dia):
    capitulos = raiz / "capitulos"
    _, prefixo, nome, _ = DIAS[dia]
    arquivos = sorted(capitulos.glob(f"{prefixo}-*.md")) + sorted(
        capitulos.glob(f"{prefixo}[a-z]-*.md")
    )
    if len(arquivos) < 2:
        raise ValueError("O pacote precisa do capítulo e do apêndice do dia.")
    return {
        "1-cardapio.txt": ("Cardápio (sumário)", [capitulos / "00-cardapio.md"]),
        "2-prologo-e-introducao.txt": ("Prólogo e Introdução", [capitulos / "00-prologo-e-introducao.md"]),
        f"3-{dia}.txt": (nome, arquivos),
        "4-conclusao.txt": ("Conclusão", [capitulos / "08-conclusao-e-finais.md"]),
        "5-pos-conclusao.txt": ("Pós-Conclusão (o pedido da IAí Chef)", [capitulos / "08c-pos-conclusao-iai-chef.md"]),
    }


def preparar(raiz, estado, conteudo_estado):
    """Calcula entradas e saídas antes de criar qualquer arquivo."""
    revisao = raiz / "revisao"
    grupos = fontes(raiz, estado["dia"])
    entradas = {}
    saidas = {}
    for numero, (nome, (titulo, arquivos)) in enumerate(grupos.items(), 1):
        for arquivo in arquivos:
            entradas[arquivo.relative_to(raiz).as_posix()] = texto(arquivo)
        saidas[nome] = peca(numero, titulo, arquivos)

    contexto = []
    for nome in ("AGENTS.md", "revisao/LEIA-ME.md", "docs/instrucoes-do-projeto-colar.txt"):
        entradas[nome] = texto(raiz / nome)
        contexto.append(f"ARQUIVO: {nome}\n\n{entradas[nome]}")
    entradas["revisao/ESTADO.json"] = conteudo_estado
    contexto.append("ESTADO DESTA VERSÃO\n\n" + conteudo_estado)
    for campo in ("resposta", "volta"):
        if estado.get(campo):
            arquivo = seguro(revisao, estado[campo])
            nome = arquivo.relative_to(raiz).as_posix()
            entradas[nome] = texto(arquivo)
            contexto.append(f"REGISTRO ANTERIOR: {nome}\n\n{entradas[nome]}")

    nome_prompt = "revisao/PROMPT-REVISAO.md"
    entradas[nome_prompt] = texto(raiz / nome_prompt)
    _, _, dia_completo, descricao = DIAS[estado["dia"]]
    prompt = entradas[nome_prompt].replace("{{DIA}}", dia_completo).replace("{{PECA3}}", descricao)
    contexto.append("PEDIDO DE REVISÃO — OS MESMOS ONZE CRITÉRIOS\n\n" + prompt)
    saidas["COLAR-NA-IA.txt"] = (
        "MENU DA TRANSFORMAÇÃO — CONTINUIDADE ENTRE IAs\n"
        f"Pacote: {estado['pacote_atual']}\n"
        "As instruções e os registros abaixo acompanham as cinco fontes do livro.\n"
        "O estado é uma fotografia desta versão; confira o estado atual ao retomar pelo repositório.\n\n"
        + "\n\n---\n\n".join(contexto).rstrip() + "\n"
    )
    return entradas, saidas


def montar(raiz, dia):
    raiz = raiz.resolve()
    estado = ler_estado(raiz)
    if dia != estado["dia"]:
        raise ValueError("O dia pedido não está ativo. Atualize ESTADO.json conforme a escolha do autor.")
    revisao = raiz / "revisao"
    rodada = seguro(revisao, estado["rodada_ativa"])
    numeros = [int(p.name[7:]) for p in rodada.glob("versao-*")
               if p.is_dir() and re.fullmatch(r"versao-\d+", p.name)]
    legado = 1 if any(rodada.glob("*.txt")) else 0
    numero = max([legado] + numeros) + 1
    destino = rodada / f"versao-{numero:02d}"
    estado["pacote_atual"] = destino.relative_to(revisao).as_posix()
    novo_estado = json_texto(estado)
    entradas, saidas = preparar(raiz, estado, novo_estado)
    resultado = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=raiz, capture_output=True, text=True, check=False
    )
    base = resultado.stdout.strip() if resultado.returncode == 0 else None
    manifesto = {
        "versao_manifesto": 1,
        "gerado_em": datetime.now(timezone.utc).isoformat(),
        "dia": dia,
        "commit_base": base,
        "origem": "Arquivos de trabalho; os hashes abaixo identificam o conteúdo, inclusive alterações ainda não commitadas.",
        "normalizacao": "UTF-8, quebras de linha LF",
        "entradas": {nome: resumo(valor) for nome, valor in entradas.items()},
        "saidas": {nome: resumo(valor) for nome, valor in saidas.items()},
    }
    # mkdir exclusivo e abertura em x impedem sobrescrever uma versão existente.
    rodada.mkdir(parents=True, exist_ok=True)
    destino.mkdir(exist_ok=False)
    for nome, conteudo in {**saidas, "MANIFESTO.json": json_texto(manifesto)}.items():
        with (destino / nome).open("x", encoding="utf-8", newline="\n") as arquivo:
            arquivo.write(conteudo)
    (revisao / "ESTADO.json").write_text(novo_estado, encoding="utf-8", newline="\n")
    return destino


def main(argumentos):
    if len(argumentos) != 1 or sem_acento(argumentos[0]) not in DIAS:
        print("Uso: python revisao/montar-pacote.py <dia>")
        print("Cada montagem cria outra versão. --forcar não é permitido.")
        return 1
    try:
        destino = montar(RAIZ, sem_acento(argumentos[0]))
    except (OSError, ValueError, KeyError, TypeError) as erro:
        print(f"Não foi possível montar: {erro}")
        return 1
    print(f"Nova versão: {destino}")
    print("Entregue as cinco fontes e COLAR-NA-IA.txt desta pasta à IA.")
    print("Confira com: python revisao/verificar.py")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
