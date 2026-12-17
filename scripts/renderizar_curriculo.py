#!/usr/bin/env python3
"""Gera o currículo em PDF A4 com Chrome/Chromium, sem pacotes Python extras."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    raiz = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, default=raiz / "thiago_roberto_alves_curriculo.pdf")
    args = parser.parse_args()
    navegador = os.environ.get("CHROME_BIN") or next(
        (caminho for nome in ("google-chrome", "chromium", "chromium-browser")
         if (caminho := shutil.which(nome))), None
    )
    if not navegador:
        parser.error("Instale Chrome/Chromium ou defina CHROME_BIN com o caminho do executável.")
    saida = args.saida.resolve()
    saida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="curriculo-") as temporario:
        pdf = Path(temporario) / "thiago_roberto_alves_curriculo.pdf"
        resultado = subprocess.run([
            navegador, "--headless", "--disable-gpu", "--no-pdf-header-footer",
            f"--user-data-dir={temporario}/perfil", f"--print-to-pdf={pdf}",
            (raiz / "thiago_roberto_alves_curriculo.html").as_uri(),
        ], capture_output=True, text=True, timeout=60)
        if resultado.returncode or not pdf.exists() or pdf.stat().st_size == 0:
            raise SystemExit(f"Falha ao gerar PDF:\n{resultado.stderr}")
        shutil.copyfile(pdf, saida)
    print(f"PDF gerado: {saida}")


if __name__ == "__main__":
    main()
