#!/usr/bin/env python3
"""Confere integridade e registros, sem criar critérios editoriais adicionais."""
import importlib.util
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("pacotes", Path(__file__).with_name("montar-pacote.py"))
pacotes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pacotes)

ETAPAS = {"preparacao", "em_revisao", "em_correcao", "corrigida_com_pendencias",
          "pronta_para_conferencia", "encerrada"}
DECISOES = {"aplicado", "parcial", "pendente", "nao_aplicado"}


def linhas_numeradas(conteudo):
    linhas = {}
    for linha in conteudo.splitlines():
        partes = [p.strip() for p in linha.strip().strip("|").split("|")]
        if linha.lstrip().startswith("|") and partes[0].isdigit():
            numero = int(partes[0])
            if numero in linhas:
                raise ValueError(f"Número repetido na tabela: {numero}")
            linhas[numero] = partes[1:]
    return linhas


def verificar(raiz=RAIZ):
    erros = []
    try:
        raiz = raiz.resolve()
        revisao = raiz / "revisao"
        estado = pacotes.ler_estado(raiz)
        if estado.get("etapa") not in ETAPAS:
            erros.append("Etapa desconhecida no estado.")
        pendencias = estado["pendencias"]
        ids = set()
        itens_pendentes = set()
        for pendencia in pendencias:
            if not pendencia["id"] or pendencia["id"] in ids:
                erros.append("Identificador de pendência vazio ou duplicado.")
            ids.add(pendencia["id"])
            if not pendencia["descricao"] or not pendencia["tipo"]:
                erros.append("Pendência sem descrição ou tipo.")
            if not isinstance(pendencia["obrigatoria"], bool):
                erros.append("Obrigatoriedade de pendência precisa ser booleana.")
            itens_pendentes.update(pendencia["itens"])
        if any(p["obrigatoria"] for p in pendencias) and estado["etapa"] in {
            "pronta_para_conferencia", "encerrada"
        }:
            erros.append("A etapa declara conclusão sem resolver pendências obrigatórias.")

        resposta = {}
        if estado.get("resposta"):
            resposta = linhas_numeradas(pacotes.texto(pacotes.seguro(revisao, estado["resposta"])))
            if not resposta:
                erros.append("O parecer não contém apontamentos numerados.")
        if estado.get("volta"):
            volta = linhas_numeradas(pacotes.texto(pacotes.seguro(revisao, estado["volta"])))
            if set(volta) != set(resposta):
                erros.append(f"Cobertura da VOLTA divergente: faltam {sorted(set(resposta) - set(volta))}; sobram {sorted(set(volta) - set(resposta))}.")
            for numero, colunas in volta.items():
                if len(colunas) != 3 or colunas[0] not in DECISOES or not all(colunas):
                    erros.append(f"Registro inválido na VOLTA: {numero}.")
                    continue
                if colunas[0] in {"parcial", "pendente"} and numero not in itens_pendentes:
                    erros.append(f"Item {numero} sem pendência no estado.")
                if colunas[0] in {"aplicado", "nao_aplicado"} and numero in itens_pendentes:
                    erros.append(f"Item {numero} tem pendência incompatível com {colunas[0]}.")
        elif estado["etapa"] not in {"preparacao", "em_revisao"}:
            erros.append("A etapa exige uma VOLTA registrada.")
        if itens_pendentes - set(resposta):
            erros.append("Pendência aponta número ausente do parecer.")

        pacote = pacotes.seguro(revisao, estado["pacote_atual"])
        if pacote.parent != revisao / estado["rodada_ativa"] or not re.fullmatch(r"versao-\d+", pacote.name):
            erros.append("Pacote atual fora das versões da rodada ativa.")
        manifesto = json.loads(pacotes.texto(pacote / "MANIFESTO.json"))
        if manifesto.get("versao_manifesto") != 1 or manifesto.get("dia") != estado["dia"]:
            erros.append("Manifesto incompatível com o estado.")
        entradas, saidas = pacotes.preparar(raiz, estado, pacotes.texto(revisao / "ESTADO.json"))
        for grupo, esperado in (("entradas", entradas), ("saidas", saidas)):
            declarado = manifesto[grupo]
            if set(esperado) != set(declarado):
                erros.append(f"Lista de {grupo} divergente do manifesto.")
            for nome, conteudo in esperado.items():
                if declarado.get(nome) != pacotes.resumo(conteudo):
                    erros.append(f"{grupo}: conteúdo atual diverge da versão: {nome}")
        for nome, hash_esperado in manifesto["saidas"].items():
            arquivo = pacotes.seguro(pacote, nome)
            if pacotes.resumo(pacotes.texto(arquivo)) != hash_esperado:
                erros.append(f"Arquivo exportado foi alterado: {nome}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        erros.append(f"Estrutura não verificável: {erro}")
    return erros


def main():
    erros = verificar()
    if erros:
        for erro in erros:
            print(f"ERRO: {erro}")
        return 1
    estado = pacotes.ler_estado(RAIZ)
    print(f"OK: integridade, fontes atuais e registros de {estado['rodada_ativa']}.")
    print(f"Etapa: {estado['etapa']}; pendências registradas: {len(estado['pendencias'])}.")
    print("Esta conferência não valida memórias, qualidade editorial ou execução culinária.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
