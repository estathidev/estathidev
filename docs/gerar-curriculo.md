# Atualizar e gerar o currículo

Edite [thiago_roberto_alves_curriculo.html](../thiago_roberto_alves_curriculo.html) e execute na raiz do repositório:

```bash
python3 scripts/renderizar_curriculo.py
```

Requisitos: Python 3.8+ e Google Chrome ou Chromium. O script gera `thiago_roberto_alves_curriculo.pdf` em A4 retrato, com texto selecionável e links. O HTML usa a foto local `fodo_de_perfil.jpg` e não depende de serviços externos para renderizar.

Para indicar outro executável, defina `CHROME_BIN`. Para gerar uma prévia sem substituir o PDF atual:

```bash
python3 scripts/renderizar_curriculo.py --saida /tmp/curriculo-previa.pdf
```

Também é possível abrir o HTML no navegador e usar **Imprimir / Salvar PDF**, com papel A4, escala 100%, sem cabeçalhos e rodapés e com gráficos de fundo habilitados.

Confira a paginação, a legibilidade e os links depois de cada atualização. A versão atual tem uma página, foto, barra lateral azul e cartões. Os arquivos em `old_versions/` são históricos e não geram o currículo atual.

O README do perfil usa endereços completos do GitHub para visualizar e baixar o PDF. Atualize HTML e PDF juntos ao publicar alterações.
