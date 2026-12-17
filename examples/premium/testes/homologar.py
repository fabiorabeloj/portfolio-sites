"""Homologa o simulador de reservas no navegador e grava o resultado obtido.

Uso: python testes/homologar.py            (a partir de examples/premium)
Requer Python 3.10+, o pacote playwright e o Microsoft Edge ou o Chrome.
O relógio da página fica fixo em 17/12/2026 para o ensaio ser repetível.
"""

import argparse
import functools
import http.server
import json
import re
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
HOJE = "2026-12-17T12:00:00-03:00"
PAGINAS = {"PT": "reservar/", "EN": "en/", "ES": "es/"}
TELAS = {"computador": (1440, 900), "celular": (390, 844)}

# id, regra, suíte, pessoas, chegada, saída, resultado esperado
# Esperado: total em reais, "recusa" ou nome do erro previsto em data-textos.
CASOS = [
    ("R01", "Uma noite de sábado é recusada", "neblina", 2, "2027-03-06", "2027-03-07", "erroMinimo"),
    ("R02", "Duas noites com sábado são aceitas", "neblina", 2, "2027-03-05", "2027-03-07", 1780),
    ("R03", "Uma noite em dia comum é aceita", "neblina", 2, "2027-03-09", "2027-03-10", 890),
    ("R04", "Uma noite em véspera de feriado é recusada", "neblina", 2, "2027-04-20", "2027-04-21", "erroMinimo"),
    ("R05", "Quatro noites não têm desconto", "neblina", 2, "2027-03-08", "2027-03-12", 3560),
    ("R06", "Cinco noites têm 10% de desconto", "neblina", 2, "2027-03-08", "2027-03-13", 4005),
    ("R07", "Cinco noites com feriado não têm desconto", "neblina", 2, "2027-04-19", "2027-04-24", 4450),
    ("R08", "Saída no mesmo dia da chegada é recusada", "neblina", 2, "2027-03-09", "2027-03-09", "erroDatas"),
    ("R09", "Chegada no passado é recusada", "neblina", 2, "2026-12-10", "2026-12-14", "erroPassado"),
    ("R10", "Quatro pessoas só cabem na Casa do Mirante", "mirante", 4, "2027-03-05", "2027-03-07", 2980),
]

PREENCHER = """([suite, pessoas, chegada, saida]) => {
  const f = document.getElementById('form-reserva');
  const muda = (el, v) => { el.value = v; el.dispatchEvent(new Event('change', {bubbles: true})); };
  muda(f.querySelector('#hosp'), String(pessoas));
  const r = f.querySelector(`input[name="suite"][value="${suite}"]`);
  if (!r.disabled) { r.checked = true; r.dispatchEvent(new Event('change', {bubbles: true})); }
  muda(f.querySelector('#in'), chegada);
  muda(f.querySelector('#out'), saida);
  return {
    erro: f.querySelector('#err').textContent.trim(),
    valor: f.querySelector('#sum-val').textContent.trim(),
    suites: [...f.querySelectorAll('input[name="suite"]:not(:disabled)')].map(e => e.value),
    textos: JSON.parse(f.dataset.textos),
  };
}"""


def servir():
    classe = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ / "site"))
    classe.func.log_message = lambda *a: None
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), classe)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor, f"http://127.0.0.1:{servidor.server_port}/"


def avaliar(caso, tela):
    _, _, suite, pessoas, _, _, esperado = caso
    if isinstance(esperado, int):
        numero = re.sub(r"\D", "", tela["valor"])
        passou = not tela["erro"] and numero == str(esperado)
        if pessoas == 4:
            passou = passou and tela["suites"] == [suite]
        return passou, tela["valor"].replace("\xa0", " ") or tela["erro"]
    return tela["erro"] == tela["textos"][esperado] and tela["valor"] == "—", tela["erro"] or tela["valor"]


def main():
    opcoes = argparse.ArgumentParser(description=__doc__)
    opcoes.add_argument("--canal", default="msedge", help="msedge ou chrome")
    opcoes.add_argument("--capturas", action="store_true", help="refaz as imagens de R01 e R06")
    args = opcoes.parse_args()
    servidor, base = servir()
    linhas, erros_js = [], []
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel=args.canal)
        for tela, (largura, altura) in TELAS.items():
            for idioma, caminho in PAGINAS.items():
                contexto = navegador.new_context(viewport={"width": largura, "height": altura},
                                                 timezone_id="America/Sao_Paulo", reduced_motion="reduce")
                pagina = contexto.new_page()
                pagina.on("pageerror", lambda e: erros_js.append(str(e)))
                pagina.clock.set_fixed_time(HOJE)
                for caso in CASOS:
                    pagina.goto(base + caminho)
                    lido = pagina.evaluate(PREENCHER, [caso[2], caso[3], caso[4], caso[5]])
                    passou, obtido = avaliar(caso, lido)
                    linhas.append({"caso": caso[0], "regra": caso[1], "idioma": idioma, "tela": tela,
                                   "esperado": caso[6], "obtido": obtido, "passou": passou})
                    if args.capturas and idioma == "PT" and tela == "computador" and caso[0] in ("R01", "R06"):
                        pagina.locator("#form-reserva").screenshot(path=RAIZ / f"testes/{caso[0]}.png")
                contexto.close()
        navegador.close()
    servidor.shutdown()
    falhas = [l for l in linhas if not l["passou"]]
    resumo = {"data_simulada": HOJE, "casos": len(CASOS), "execucoes": len(linhas),
              "passaram": len(linhas) - len(falhas), "falharam": len(falhas), "erros_javascript": erros_js}
    (RAIZ / "testes/resultado.json").write_text(
        json.dumps({"resumo": resumo, "execucoes": linhas}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    print(json.dumps(resumo, ensure_ascii=False))
    for l in falhas:
        print("FALHOU", l)
    raise SystemExit(bool(falhas or erros_js))


if __name__ == "__main__":
    main()
