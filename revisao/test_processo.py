"""Regressões de preservação, rastreabilidade e conteúdo dos pacotes.

Execute: python -m unittest discover -s revisao -p "test_*.py"
"""
import contextlib
import io
import json
import re
import tempfile
import time
import unittest
from pathlib import Path

import verificar

pacotes = verificar.pacotes


class ProcessoTest(unittest.TestCase):
    def setUp(self):
        self.temporario = tempfile.TemporaryDirectory()
        self.addCleanup(self.limpar_temporario)
        self.raiz = Path(self.temporario.name)
        self.revisao = self.raiz / "revisao"
        self.rodada = self.revisao / "rodada-05-terca"
        self.rodada.mkdir(parents=True)
        self.estado = {
            "versao_processo": 1,
            "dia": "terca",
            "rodada_ativa": "rodada-05-terca",
            "etapa": "corrigida_com_pendencias",
            "pacote_atual": None,
            "resposta": "rodada-05-terca/RESPOSTA.md",
            "volta": "rodada-05-terca/VOLTA.md",
            "pendencias": [{"id": "teste", "tipo": "teste_culinario", "descricao": "Testar na cozinha",
                            "itens": [1], "obrigatoria": True}],
        }
        self.escrever("revisao/ESTADO.json", pacotes.json_texto(self.estado))
        for nome in ("00-cardapio.md", "00-prologo-e-introducao.md", "07-terca.md", "07b-apendice.md",
                     "08-conclusao-e-finais.md", "08c-pos-conclusao-iai-chef.md"):
            self.escrever(f"capitulos/{nome}", "<!-- NOTA_PRIVADA -->\nTexto público.\n")
        for nome in ("AGENTS.md", "revisao/LEIA-ME.md", "docs/instrucoes-do-projeto-colar.txt"):
            self.escrever(nome, "Instrução comum.\n")
        self.escrever("revisao/PROMPT-REVISAO.md", "Revisar {{DIA}}: {{PECA3}}.\n")
        self.escrever("revisao/rodada-05-terca/RESPOSTA.md", "| 1 | receita | conferir |\n| 2 | voz | ajustar |\n")
        self.escrever("revisao/rodada-05-terca/VOLTA.md", "| 1 | parcial | texto corrigido | teste pendente |\n| 2 | aplicado | cena corrigida | relato do autor |\n")
        self.escrever("revisao/rodada-05-terca/3-terca.txt", "LEGADO INTACTO\n")

    def limpar_temporario(self):
        # Indexadores do Windows podem manter um arquivo recém-criado aberto.
        destino = Path(self.temporario.name).resolve()
        if destino.parent != Path(tempfile.gettempdir()).resolve():
            raise ValueError("Pasta de teste fora do diretório temporário esperado.")
        for tentativa in range(5):
            try:
                self.temporario.cleanup()
                return
            except PermissionError:
                if tentativa == 4:
                    raise
                time.sleep(0.2)

    def escrever(self, relativo, conteudo):
        arquivo = self.raiz / relativo
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        arquivo.write_text(conteudo, encoding="utf-8", newline="\n")

    def montar(self):
        return pacotes.montar(self.raiz, "terca")

    def test_novas_versoes_preservam_legado_parecer_e_pacote(self):
        antes = {p.name: p.read_bytes() for p in self.rodada.iterdir() if p.is_file()}
        primeira = self.montar()
        conteudos = {p.name: p.read_bytes() for p in primeira.iterdir()}
        segunda = self.montar()
        self.assertEqual((primeira.name, segunda.name), ("versao-02", "versao-03"))
        self.assertEqual(antes, {nome: (self.rodada / nome).read_bytes() for nome in antes})
        self.assertEqual(conteudos, {p.name: p.read_bytes() for p in primeira.iterdir()})
        self.assertEqual(verificar.verificar(self.raiz), [])

    def test_forcar_nao_regrava(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(pacotes.main(["terca", "--forcar"]), 1)
        self.assertEqual(list(self.rodada.glob("versao-*")), [])

    def test_exportacao_remove_notas_e_leva_contexto(self):
        pacote = self.montar()
        self.assertNotIn("NOTA_PRIVADA", (pacote / "3-terca.txt").read_text(encoding="utf-8"))
        contexto = (pacote / "COLAR-NA-IA.txt").read_text(encoding="utf-8")
        self.assertIn("Instrução comum.", contexto)
        self.assertIn("relato do autor", contexto)
        self.assertNotIn("{{DIA}}", contexto)

    def test_detecta_snapshot_alterado(self):
        pacote = self.montar()
        (pacote / "3-terca.txt").write_text("alterado", encoding="utf-8")
        self.assertTrue(any("Arquivo exportado foi alterado" in erro for erro in verificar.verificar(self.raiz)))

    def test_detecta_fonte_editada_depois_da_montagem(self):
        self.montar()
        self.escrever("capitulos/07-terca.md", "Outra cena.\n")
        self.assertTrue(any("entradas: conteúdo atual diverge" in erro for erro in verificar.verificar(self.raiz)))

    def test_detecta_item_sem_volta(self):
        self.escrever("revisao/rodada-05-terca/VOLTA.md", "| 1 | parcial | texto corrigido | teste pendente |\n")
        self.montar()
        self.assertTrue(any("faltam [2]" in erro for erro in verificar.verificar(self.raiz)))

    def test_detecta_pendencia_sem_registro(self):
        self.estado["pendencias"] = []
        self.escrever("revisao/ESTADO.json", pacotes.json_texto(self.estado))
        self.montar()
        self.assertTrue(any("Item 1 sem pendência" in erro for erro in verificar.verificar(self.raiz)))

    def test_nao_aceita_encerramento_com_pendencia(self):
        self.estado["etapa"] = "encerrada"
        self.escrever("revisao/ESTADO.json", pacotes.json_texto(self.estado))
        self.montar()
        self.assertTrue(any("pendências obrigatórias" in erro for erro in verificar.verificar(self.raiz)))

    def test_rejeita_caminho_fora_do_repositorio(self):
        self.estado["volta"] = "../../arquivo-externo.md"
        self.escrever("revisao/ESTADO.json", pacotes.json_texto(self.estado))
        with self.assertRaisesRegex(ValueError, "fora da pasta"):
            self.montar()
        self.assertEqual(list(self.rodada.glob("versao-*")), [])

    def test_nao_troca_rodada_sem_atualizar_estado(self):
        with self.assertRaisesRegex(ValueError, "não está ativo"):
            pacotes.montar(self.raiz, "sexta")

    def test_quebras_windows_nao_mudam_integridade(self):
        pacote = self.montar()
        arquivo = pacote / "3-terca.txt"
        arquivo.write_bytes(arquivo.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(verificar.verificar(self.raiz), [])


class PedidoIaiChefTest(unittest.TestCase):
    def test_json_dos_dois_modos_e_exemplo_sao_coerentes(self):
        caminho = Path(__file__).resolve().parent.parent / "capitulos/08c-pos-conclusao-iai-chef.md"
        texto = caminho.read_text(encoding="utf-8")
        objetos = [json.JSONDecoder().raw_decode(texto[m.start():])[0]
                   for m in re.finditer(r"^\{\s*$", texto, re.M)]
        self.assertEqual(len(objetos), 3)
        self.assertEqual([o["modalidade"] for o in objetos], ["tarefas", "parceria", "tarefas"])
        parceria = objetos[1]["parceria"]
        self.assertEqual({p["funcao"] for p in parceria["postos"]}, {"chapeiro", "molheiro", "montador", "expedidor"})
        self.assertEqual(set(parceria["contrato"]), {"objetivo_comum", "pronto", "ritmo", "prazo", "feedback", "discordancias"})
        for posto in parceria["postos"]:
            self.assertTrue({"pessoa", "reconhecimento", "data_reconhecimento"} <= set(posto))
        for objeto in objetos:
            ids = [p["id"] for p in objeto["pratos"]]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(all(p["status"] in {"despensa", "fogao", "mesa"} for p in objeto["pratos"]))


if __name__ == "__main__":
    unittest.main()
