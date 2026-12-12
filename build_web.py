"""Gera mgfruit_web.html a partir do main.py, embutindo os áudios em base64
(as músicas usam a versão *_web.mp3, mais leve, para o HTML não ficar gigante)."""
import base64, os

code = open("main.py", encoding="utf-8").read()

AUDIO_TAGS = {
    "snd_soco": "sfx/espada.mp3",
    "snd_poder": "sfx/fogo.mp3",
    "snd_dash": "sfx/dash.mp3",
    "snd_defesa": "sfx/defesa.mp3",
    "mus_praia": "musicas/praia_web.mp3",
    "mus_caverna": "musicas/caverna_web.mp3",
    "mus_boss": "musicas/boss_web.mp3",
}
audio_html = ""
for el_id, path in AUDIO_TAGS.items():
    if os.path.exists(path):
        b64 = base64.b64encode(open(path, "rb").read()).decode("ascii")
        audio_html += '<script type="text/plain" id="%s">%s</script>\n' % (el_id, b64)

page = """<!doctype html><meta charset="utf-8"><title>MG Fruit</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0;background:#000;color:#fff;font:14px monospace;text-align:center}
canvas{width:min(100vw,177.7vh);aspect-ratio:16/9;touch-action:none}</style>
<div id="st">Carregando Python... (precisa de internet)</div><canvas id="canvas" width="640" height="360"></canvas>
__AUDIO__<script type="text/python" id="src">__CODE__</script>
<script src="https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js"></script>
<script>(async()=>{try{const py=await loadPyodide();await py.loadPackage("pygame-ce");
py.canvas.setCanvas2D(document.getElementById("canvas"));py._api._skip_unwind_fatal_error=true;
await py.runPythonAsync(document.getElementById("src").textContent);
document.getElementById("st").textContent="WASD mover | J soco | K poder | L defender | E usar | M mapa | Espaço dash | P menu";
}catch(e){document.getElementById("st").textContent="Erro: "+e}})();</script>"""
page = page.replace("__AUDIO__", audio_html).replace("__CODE__", code)
open("mgfruit_web.html", "w", encoding="utf-8").write(page)
