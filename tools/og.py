#!/usr/bin/env python3
"""Banner de compartilhamento (1200x630) para WhatsApp, Instagram e Google: drone sobre a lavoura com a marca.

A página é gravada num arquivo e aberta por file://, para o Chromium carregar a foto, o logo e a fonte
(com set_content ele não carrega arquivos locais e o banner sai sem logo).
Rodar: python3 tools/og.py
"""
import asyncio, tempfile
from pathlib import Path
from playwright.async_api import async_playwright

RAIZ = Path(__file__).resolve().parent.parent
chrome = sorted((Path.home() / "Library/Caches/ms-playwright").glob("chromium_headless_shell-*/*/chrome-headless-shell"))[-1]
U = lambda p: (RAIZ / p).as_uri()

H = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Leve;src:url({U("assets/fonts/archivo-exp-300.woff2")})}}
@font-face{{font-family:Txt;src:url({U("assets/fonts/archivo-300.woff2")})}}
body{{margin:0}}
.c{{width:1200px;height:630px;position:relative;overflow:hidden;background:#0F3226}}
.c img.f{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 58%}}
.v{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,24,18,.78) 0%,rgba(6,24,18,.35) 34%,rgba(6,24,18,0) 52%,rgba(6,24,18,.25) 72%,rgba(6,24,18,.85) 100%)}}
.t{{position:absolute;left:0;right:0;top:54px;text-align:center;font-family:Leve;font-weight:300;font-size:50px;line-height:1.08;color:#fff;letter-spacing:-.01em;text-shadow:0 2px 24px rgba(0,0,0,.35)}}
.t span{{display:block;color:#B9DE4F}}
.b{{position:absolute;left:0;right:0;bottom:40px;display:flex;flex-direction:column;align-items:center;gap:14px}}
.b img{{width:330px}}
.b p{{margin:0;font-family:Txt;font-size:22px;color:#F0EADB;opacity:.92}}
</style>
<div class="c"><img class="f" src="{U("assets/img/lavoura-inicio-1600.webp")}">
<div class="v"></div>
<div class="t">Manutenção de drones agrícolas<span>e baterias</span></div>
<div class="b"><img src="{U("assets/img/logo-horizontal-sobre-escuro.svg")}"><p>Atendimento em todo o Brasil</p></div></div>'''


async def main():
    with tempfile.TemporaryDirectory() as tmp:
        pagina = Path(tmp) / "og.html"
        pagina.write_text(H)
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=str(chrome))
            pg = await b.new_page(viewport={"width": 1200, "height": 630})
            await pg.goto(pagina.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(RAIZ / "assets/img/og-rotoragro.jpg"), type="jpeg", quality=84)
            await b.close()

asyncio.run(main())
print("ok")
