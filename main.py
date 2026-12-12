"""MG Fruit - RPG pixel art (Android e web)."""
import array, asyncio, io, json, math, os, random, sys
import pygame

W, H = 320, 180
WEB = sys.platform == "emscripten"
SAVE = os.path.join(os.environ.get("ANDROID_PRIVATE", "."), "mgfruit.json")
C = {"k": (25, 18, 30), "w": (250, 245, 230), "y": (255, 205, 60), "r": (220, 60, 50),
     "g": (60, 160, 70), "G": (35, 105, 55), "n": (130, 80, 45), "N": (90, 52, 32),
     "t": (235, 180, 130), "b": (70, 140, 230), "s": (170, 180, 195)}
C.update(o=(245,140,40), h=(230,195,100), B=(45,70,140), d=(110,110,130))
# "largura altura|partes": elipse = cx cy rx ry cor ; traço = x1 y1 x2 y2 raio cor
ART = {
 "hero": "48 60|19 46 17 55 3 B;29 46 31 55 3 B;16 56 5 3 n;32 56 5 3 n;15 34 8 44 3 t;33 34 40 44 3 t;24 39 10 11 b;15 46 33 46 2 y;24 19 13 12 t;24 10 14 8 o;12 16 4 8 o;36 15 4 7 o;15 3 22 10 3 o;33 3 27 10 3 o;12 13 36 13 2 r;19 20 2 3 k;29 20 2 3 k;19 19 1 1 w;29 19 1 1 w;21 26 27 26 1 N;15 31 33 31 3 r;32 32 41 38 2 r",
 "vendor": "48 64|24 44 16 60 2 k;24 44 32 60 2 k;24 26 24 44 2 k;24 31 9 40 2 k;24 31 41 24 2 k;24 40 9 9 g;24 18 11 11 w;20 18 2 2 k;28 18 2 2 k;17 25 24 22 2 N;24 22 31 25 2 N;24 10 21 4 h;24 7 11 6 h;15 9 33 9 1.5 r",
 "stall": "110 90|12 30 12 86 3 N;98 30 98 86 3 N;17 24 13 13 r;36 24 13 13 w;55 24 13 13 r;74 24 13 13 w;93 24 13 13 r;55 16 50 12 r;28 62 7 7 o;46 61 7 7 r;64 62 7 7 y;82 61 7 7 g;55 75 49 10 n;10 70 100 70 2 h",
 "m": "52 48|38 36 48 30 2.5 x;48 30 45 20 2.5 x;20 36 14 44 4 x;32 36 38 44 4 x;26 32 11 11 x;26 34 6 7 t;17 28 7 39 3.5 x;35 28 45 39 3.5 x;11 14 6 6 x;41 14 6 6 x;11 14 3 3 t;41 14 3 3 t;26 15 14 13 x;21 16 6 6 t;31 16 6 6 t;26 21 9 6 t;22 15 2 2.5 k;30 15 2 2.5 k;22 23 30 23 1 k",
 "s": "48 40|24 27 22 12 x;24 21 15 17 x;16 15 4 5 w;18 24 3 4 k;31 24 3 4 k;18 23 1 1 w;31 23 1 1 w;20 32 29 32 1.5 k",
 "c": "56 40|18 28 5 36 2 x;22 30 14 38 2 x;38 28 51 36 2 x;34 30 42 38 2 x;14 22 8 14 3 x;42 22 48 14 3 x;9 10 8 8 x;47 10 8 8 x;9 5 2 4 k;47 5 2 4 k;28 26 17 11 x;22 18 22 12 2 x;34 18 34 12 2 x;22 11 3 3 w;34 11 3 3 w;22 11 1.5 1.5 k;34 11 1.5 1.5 k;23 30 33 30 1 k",
 "b": "60 40|14 18 13 8 x;46 18 13 8 x;8 24 6 7 x;18 26 5 5 x;42 26 5 5 x;52 24 6 7 x;30 22 10 12 x;24 13 20 4 3 x;36 13 40 4 3 x;26 19 2.5 2.5 r;34 19 2.5 2.5 r;27 28 27 32 1 w;33 28 33 32 1 w",
 "crown": "28 18|4 4 7 14 2.5 y;14 3 14 14 3 y;24 4 21 14 2.5 y;14 13 12 4 y;14 13 2.5 2.5 r",
 "coin": "22 22|11 11 10 10 y;11 11 6 6 h;11 7 11 15 1.5 y",
 "fruit": "26 28|13 17 11 10 x;13 9 17 3 1.5 n;19 6 6 3 g;8 13 3 3 w",
 "palm": "80 100|44 94 38 70 5 n;38 70 40 46 4.5 n;40 46 41 30 4 n;40 30 10 22 6 g;40 30 6 44 5 G;40 30 73 22 6 g;40 30 73 48 5 G;40 30 20 7 5 G;40 30 60 6 5 g;35 34 5 5 N;46 35 5 5 N",
 "rock": "40 28|16 17 13 9 s;27 19 11 7 d;20 12 8 6 s",
 "tuft": "18 12|9 10 3 4 1.5 x;9 10 9 2 1.5 x;9 10 15 4 1.5 x",
 "chest": "40 32|20 20 17 10 n;20 12 17 9 N;4 17 36 17 2 y;20 19 4 5 y;20 20 1.5 2 k",
 "boat": "130 56|62 4 62 40 2.5 N;80 20 17 17 w;65 40 60 14 n;10 37 120 37 3 N",
 "sword": "16 36|8 4 8 24 3 s;8 6 8 20 1 w;3 26 13 26 2 y;8 28 8 33 2 N",
 "wave": "40 12|3 9 12 4 2 w;12 4 20 8 2 w;20 8 28 4 2 w;28 4 37 9 2 w",
}
def ball(x, y, rx, ry):
    return "%s %s %s %s k;%s %s %s %s w" % (x, y, rx + 1.5, ry + 1.5, x, y, rx, ry)

# boneco branco: bob, pé esq, pé dir, mão esq, mão dir
POSES = {"idle0": (0, (24, 53), (40, 53), (16, 39), (48, 39)), "idle1": (1.5, (24, 53), (40, 53), (15, 40), (49, 40)),
         "walk0": (0, (19, 50), (41, 54), (21, 35), (44, 42)), "walk1": (-2, (28, 53), (36, 53), (16, 38), (48, 38)),
         "walk2": (0, (23, 54), (45, 50), (20, 42), (43, 35)), "walk3": (-2, (28, 53), (36, 53), (16, 38), (48, 38)),
         "punch": (0, (21, 53), (42, 53), (18, 38), (57, 33)), "dash": (4, (14, 48), (24, 54), (9, 34), (17, 43))}
for n, (b, lf, rf, lh, rh) in POSES.items():
    ART["h_" + n] = "64 60|" + ";".join([
        ball(*lf, 6, 4), ball(*rf, 6, 4), ball(32, 39 + b, 10, 13), ball(32, 18 + b, 15, 14),
        ball(28, 17 + b, 3, 4), ball(40, 17 + b, 3, 4),
        "28 %s 3 4 k;40 %s 3 4 k;27 %s 1.3 1.3 w;39 %s 1.3 1.3 w" % (17 + b, 17 + b, 15 + b, 15 + b),
        ball(*lh, 5, 5), ball(*rh, 7 if n == "punch" else 5, 7 if n == "punch" else 5)])
ART["dot"] = "12 12|6 6 4 4 x"

C["v"] = (170, 130, 240)
ART.update({
 "cobra": "52 44|26 36 20 7 x;38 30 9 9 x;34 22 30 32 6 x;28 16 12 11 x;28 24 4 7 h;23 14 2.5 3 k;33 14 2.5 3 k;28 25 28 33 1 r",
 "ghost": "44 50|22 20 17 17 x;22 31 17 12 x;10 42 5 7 x;22 43 5 7 x;34 42 5 7 x;16 20 3.5 5 k;28 20 3.5 5 k;22 31 4 4 k",
 "planta": "52 52|26 50 26 32 4 G;26 46 10 40 4 g;26 46 42 40 4 g;26 20 19 17 x;26 26 14 6 k;18 23 18 27 1.5 w;26 22 26 26 1.5 w;34 23 34 27 1.5 w;17 12 3 3 w;35 12 3 3 w",
 "sapo": "52 40|10 32 9 6 x;42 32 9 6 x;26 27 18 12 x;26 31 11 7 h;16 13 8 8 x;36 13 8 8 x;16 12 4 4 w;36 12 4 4 w;16 12 2 2 k;36 12 2 2 k;18 24 34 24 1.5 k",
 "cog": "48 48|24 36 10 11 h;24 18 22 14 x;14 14 4 4 w;32 11 5 4 w;37 22 3 3 w;20 35 2 3 k;28 35 2 3 k",
 "golem": "56 56|20 42 17 52 6 x;36 42 39 52 6 x;28 32 16 14 x;13 28 6 44 6 x;43 28 50 44 6 x;28 14 11 10 x;23 14 3 2 y;33 14 3 2 y;28 32 5 6 w",
 "kraken": "80 70|20 44 4 64 6 x;30 48 22 66 6 x;50 48 58 66 6 x;60 44 76 64 6 x;18 38 4 30 4 x;62 38 76 30 4 x;40 26 26 25 x;31 32 7 8 w;49 32 7 8 w;32 33 3 5 k;48 33 3 5 k;34 44 46 44 2 k",
 "cactus": "48 60|24 56 24 10 7 g;24 34 10 34 4 g;10 34 10 22 4 g;24 40 38 40 4 g;38 40 38 26 4 g;24 9 4 4 r",
 "crystal": "48 56|24 52 24 8 7 v;14 52 6 28 5 v;34 52 42 24 5 v;22 40 23 16 2 w",
 "grave": "36 44|18 16 14 14 s;18 38 18 18 14 s;18 12 18 28 2 d;12 18 24 18 2 d",
})
# Mar 2: ilha;inimigo;desenho;cor;chefe;bioma
BIOMES = {"d": ((225, 185, 110), "cactus"), "p": ((85, 110, 70), "cog"), "c": ((150, 130, 190), "crystal"),
          "f": ((80, 85, 100), "grave"), "v": ((95, 65, 65), "rock"), "j": ((90, 170, 110), "palm")}
MAR2 = """Dunas;Escorpião;c;215,150,60;Faraó Escorpião;d
Oásis;Naja;cobra;110,170,70;Rainha Naja;d
Pirâmide;Múmia;ghost;220,205,160;Múmia Imperial;d
Vale dos Espinhos;Cacto Vivo;planta;70,150,80;Senhor Espinho;d
Pântano;Sapo;sapo;90,170,60;Rei Sapo;p
Bosque Fungo;Cogumelo;cog;200,70,90;Grão-Cogumelo;p
Lodaçal;Slime Tóxico;s;150,210,50;Super Slime Tóxico;p
Selva Faminta;Carnívora;planta;170,70,150;Mãe Devoradora;p
Cristal;Golem de Cristal;golem;150,120,230;Colosso de Cristal;c
Ametista;Morcego Cristal;b;190,110,220;Duquesa Ametista;c
Safira;Caranguejo Safira;c;60,110,220;Guardião Safira;c
Prisma;Slime Prisma;s;240,130,200;Super Slime Prisma;c
Cemitério;Fantasma;ghost;200,230,240;Rei Fantasma;f
Neblina;Lobisomem;m;120,120,140;Alfa da Neblina;f
Naufrágio;Pirata Fantasma;ghost;110,220,170;Capitão Afogado;f
Torre Negra;Morcego Sombrio;b;90,60,110;Lorde Sombrio;f
Cinzas;Golem de Lava;golem;230,90,40;Titã de Lava;v
Magma;Salamandra;cobra;240,120,30;Serpente de Magma;v
Trovão;Gorila Elétrico;m;230,200,60;Gorila Trovão;v
Jardim Final;Sentinela;golem;90,190,130;Guardião Supremo;j""".split("\n")

# nome, desenho, cor, chefe
THEMES = [("Macaco", "m", (150, 90, 50), "Rei Macaco"), ("Slime de Fogo", "s", (240, 100, 40), "Super Slime de Fogo"),
 ("Caranguejo", "c", (215, 55, 60), "Caranguejo Titã"), ("Morcego", "b", (120, 70, 160), "Conde Morcego"),
 ("Slime de Gelo", "s", (110, 200, 240), "Super Slime de Gelo")]
ILHAS = ["Selva", "Vulcão", "Coral", "Caverna", "Neve"]
FRUITS = {"Fogo": (200, 2.5, (245, 100, 35)), "Gelo": (600, 3.0, (120, 210, 255)), "Raio": (1500, 4.0, (255, 225, 50)),
          "Trevas": (3000, 5.0, (150, 70, 200)), "Dragão": (6000, 7.0, (60, 200, 120))}
CARDS = {"Força": "+15% dano", "Vida": "+20% vida", "Energia": "+30 energia", "Defesa": "-8% dano sofrido",
         "Veloz": "+10% corrida", "Poder": "+25% fruta", "Ganância": "+25% dinheiro"}
BTN = {"SOCO": (290, 145, 21), "PODER": (248, 158, 17), "DEF": (290, 101, 17),
       "USAR": (213, 163, 14), "MAPA": (302, 34, 13),
       "DASH": (252, 120, 16), "MENU": (302, 66, 13)}

cache, txt = {}, {}
def shade(c, k):
    return tuple(max(0, min(255, v + k)) for v in c)

# --- áudio ---
# Efeitos e músicas de verdade (arquivos). No PC/Android vêm de sfx/ e musicas/;
# no navegador (arquivo único) vêm embutidos em base64 no próprio HTML.
AUDIO_FILES = {"soco": "sfx/espada.mp3", "poder": "sfx/fogo.mp3",
               "dash": "sfx/dash.mp3", "defesa": "sfx/defesa.mp3"}
MUSIC_FILES = {"praia": "musicas/praia.mp3", "caverna": "musicas/caverna.mp3", "boss": "musicas/boss.mp3"}

SR = 44100  # precisa bater com a frequência do pygame.mixer.init() lá embaixo
SOUND_OK = False
SFX, MUSIC_SRC = {}, {}

def _read_file(path):
    try:
        with open(path, "rb") as f:
            return f.read()
    except Exception:
        return None

def _read_web(el_id):
    try:
        from js import document
        import base64
        el = document.getElementById(el_id)
        return base64.b64decode(el.textContent) if el is not None else None
    except Exception as ex:
        print("audio web:", el_id, ex)
        return None

def _synth(notes):
    """notes: [(freq_hz, dur_s, onda, volume, slide_hz), ...] tocadas em sequência."""
    buf = array.array("h")
    for freq, dur, wave, vol, slide in notes:
        n = max(1, int(SR * dur))
        for i in range(n):
            t = i / SR
            f = freq + slide * t
            ph = (t * f) % 1
            if wave == "sine":
                s = math.sin(ph * 6.2832)
            elif wave == "tri":
                s = 4 * abs(ph - .5) - 1
            elif wave == "noise":
                s = random.uniform(-1, 1)
            else:
                s = 1.0 if ph < .5 else -1.0
            env = (1 - i / n) ** .5
            buf.append(int(max(-1, min(1, s)) * vol * env * 13000))
    return buf

def seq(*notes):
    return pygame.mixer.Sound(buffer=_synth(notes))

def build_audio():
    global SFX, MUSIC_SRC
    SFX = {}
    for key, path in AUDIO_FILES.items():
        data = _read_web("snd_" + key) if WEB else _read_file(path)
        if data:
            try:
                SFX[key] = pygame.mixer.Sound(file=io.BytesIO(data))
            except Exception as ex:
                print("sfx:", key, ex)
    # reservas sintetizadas (sem arquivo próprio, ou se o arquivo falhar ao carregar)
    SFX.setdefault("soco", seq((160, .05, "tri", .5, 500)))
    SFX.setdefault("poder", seq((420, .16, "sine", .4, 220)))
    SFX.setdefault("dash", seq((500, .08, "noise", .15, -300)))
    SFX.setdefault("defesa", seq((700, .06, "sine", .4, 0)))
    SFX.setdefault("dano", seq((220, .1, "tri", .45, -180)))
    SFX.setdefault("morte_inimigo", seq((440, .05, "tri", .35, 0), (280, .07, "tri", .3, -130)))
    SFX.setdefault("moeda", seq((784, .04, "sine", .3, 0), (1046, .06, "sine", .32, 0)))
    SFX.setdefault("levelup", seq((523, .07, "tri", .35, 0), (659, .07, "tri", .35, 0),
                   (784, .07, "tri", .38, 0), (1046, .14, "tri", .4, 0)))
    SFX.setdefault("compra", seq((660, .05, "sine", .3, 0), (880, .07, "sine", .32, 0)))
    SFX.setdefault("click", seq((900, .025, "sine", .18, 0)))
    SFX.setdefault("carta", seq((784, .05, "sine", .3, 0), (988, .05, "sine", .3, 0), (1318, .08, "sine", .32, 0)))
    SFX.setdefault("fanfarra", seq((523, .09, "tri", .38, 0), (659, .09, "tri", .38, 0),
                   (784, .09, "tri", .4, 0), (1046, .2, "tri", .42, 0)))
    SFX.setdefault("morte", seq((260, .45, "tri", .4, -200)))
    MUSIC_SRC = {}
    for key, path in MUSIC_FILES.items():
        if WEB:
            data = _read_web("mus_" + key)
            if data:
                MUSIC_SRC[key] = data
        elif os.path.exists(path):
            MUSIC_SRC[key] = path

def sprite(name, color=(200, 200, 200), scale=1):
    key = (name, color, scale)
    if key not in cache:
        size, body = ART[name].split("|")
        w, h = (int(int(v) * scale) for v in size.split())
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        for part in body.split(";"):
            *n, c = part.split()
            n = [float(v) * scale for v in n]
            col = color if c == "x" else C[c]
            line = len(n) == 5
            x1, y1 = n[0], n[1]
            x2, y2 = (n[2], n[3]) if line else (x1, y1)
            rx, ry = (n[4], n[4]) if line else (n[2], n[3])
            vx, vy = x2 - x1, y2 - y1
            ll = vx * vx + vy * vy or 1
            for y in range(max(0, int(min(y1, y2) - ry)), min(h, int(max(y1, y2) + ry) + 1)):
                for x in range(max(0, int(min(x1, x2) - rx)), min(w, int(max(x1, x2) + rx) + 1)):
                    t = max(0, min(1, ((x + .5 - x1) * vx + (y + .5 - y1) * vy) / ll))
                    dx, dy = (x + .5 - x1 - t * vx) / rx, (y + .5 - y1 - t * vy) / ry
                    d = dx * dx + dy * dy
                    if d <= 1:
                        k = 28 if dx + dy < -.6 else -32 if dx + dy > .6 else 0
                        s.set_at((x, y), shade(col, k - (18 if d > .8 else 0)))
        edge = pygame.mask.from_surface(s).to_surface(setcolor=C["k"], unsetcolor=(0, 0, 0, 0))
        out = pygame.Surface((w + 4, h + 4), pygame.SRCALPHA)
        for ox, oy in ((0, 2), (4, 2), (2, 0), (2, 4), (1, 1), (3, 3), (1, 3), (3, 1)):
            out.blit(edge, (ox, oy))
        out.blit(s, (2, 2))
        cache[key] = out
    return cache[key]

def blob(w, h, color, round_=False):
    """Botões, barras e painéis (tamanho lógico, desenhados em 2x)."""
    key = ("blob", w, h, color, round_)
    if key not in cache:
        s, rnd = pygame.Surface((w, h), pygame.SRCALPHA), random.Random(w * h)
        p = 2 if round_ else 6
        for y in range(h):
            for x in range(w):
                d = abs((x + .5) / w * 2 - 1) ** p + abs((y + .5) / h * 2 - 1) ** p
                if d <= 1:
                    k = rnd.choice((-5, 0, 0, 5)) + (20 if y < h / 3 else 0)
                    s.set_at((x, y), C["k"] if d > (.75 if round_ else .8) and h > 8 else shade(color, k))
        cache[key] = pygame.transform.scale2x(s)
    return cache[key]

def load(slot=""):
    try:
        if WEB:
            from js import localStorage
            return json.loads(str(localStorage.getItem("mgfruit" + slot) or "{}"))
        with open(SAVE[:-5] + slot + ".json") as f:
            return json.load(f)
    except Exception:
        return {}

def fresh():
    return dict(lvl=1, xp=0, money=0, sea=0, isle=0, unlocked=0, fruit=None, sword=False, boat=False,
                cards={k: 0 for k in CARDS}, chests=[])

CREDITS = ["MG FRUIT", "", "O Kraken foi derrotado!", "O Mar 3 está liberado.", "", "CRÉDITOS",
           "Um jogo feito pelo Dev", "Ideia e criação: Dev", "", "Obrigado por jogar!"]

class Game:
    def __init__(self):
        self.p = fresh()
        self.p.update(load())
        self.hp, self.en = self.maxhp(), self.maxen()
        self.dest = min(self.p["isle"] + 1, 19)
        self.menu, self.msg, self.msgt, self.pops = None, "", 0, []
        self.fingers, self.joy, self.t, self.savet = {}, (0, 0), 0, 0
        self.cur_music = None
        self.font = pygame.font.Font(None, 25)
        self.enter(self.p["isle"])
        self.quit, self.ending, self.ct = False, False, 0
        self.home()

    # atributos
    def card(self, k): return self.p["cards"].get(k, 0)
    def maxhp(self): return int((100 + 12 * (self.p["lvl"] - 1)) * (1 + .2 * self.card("Vida")))
    def maxen(self): return 100 + 30 * self.card("Energia")
    def dmg(self): return (10 + 3 * (self.p["lvl"] - 1)) * (1 + .15 * self.card("Força"))
    def need(self): return int(50 * self.p["lvl"] ** 1.5)

    def save(self, slot=""):
        try:
            data = json.dumps(self.p)
            if WEB:
                from js import localStorage
                localStorage.setItem("mgfruit" + slot, data)
            else:
                path = SAVE[:-5] + slot + ".json"
                with open(path + ".tmp", "w") as f:
                    f.write(data)
                os.replace(path + ".tmp", path)
            return True
        except Exception as e:
            print("save:", e)
            return False

    def cfg(self, k):
        return self.p.get("cfg", {}).get(k, k != "grande")

    def big(self):
        return 1.18 if self.cfg("grande") else 1

    def snd(self, name, vol=1.0):
        if SOUND_OK and self.cfg("som") and name in SFX:
            s = SFX[name]
            s.set_volume(vol * .5)
            s.play()

    def music(self, key):
        if getattr(self, "cur_music", None) == key:
            return
        self.cur_music = key
        if not SOUND_OK:
            return
        try:
            if key and self.cfg("musica") and key in MUSIC_SRC:
                src = MUSIC_SRC[key]
                pygame.mixer.music.load(src if isinstance(src, str) else io.BytesIO(src))
                pygame.mixer.music.set_volume(.4)
                pygame.mixer.music.play(loops=-1)
            else:
                pygame.mixer.music.stop()
        except Exception as ex:
            print("music:", ex)

    def music_sync(self):
        key = self.cur_music
        self.cur_music = None
        self.music(key)

    def options(self):
        def toggle(k):
            self.p.setdefault("cfg", {})[k] = not self.cfg(k)
            self.save()
            if k == "musica":
                self.music_sync()
            self.options()
        names = {"som": "Som", "musica": "Música", "tremor": "Tremor", "efeitos": "Efeitos",
                 "numeros": "Número de dano", "grande": "Botões grandes"}
        self.menu = ("Configurações", [("%s: %s" % (v, "SIM" if self.cfg(k) else "NÃO"), lambda k=k: toggle(k))
                     for k, v in names.items()] + ([] if "ANDROID_ARGUMENT" in os.environ else
                     [("Teste: ir ao Mar 2", self.test2)]) + [("Voltar", self.back)], False)

    def home(self):
        self.mode, self.back, self.msgt = "title", self.home, 0
        self.fingers.clear()
        self.joy = (0, 0)
        self.music("praia")
        self.menu = ("", [("Iniciar", self.start), ("Carregar jogo", lambda: self.slots(False)),
                          ("Opções", self.options), ("Sair", self.leave)], False)

    def play(self):
        self.menu = None
        self.enter(self.p["isle"])

    def start(self):
        p = self.p
        if p["lvl"] == 1 and not p["money"] and not p["xp"]:
            return self.play()
        self.menu = ("Iniciar", [("Continuar (Nv %d)" % p["lvl"], self.play), ("Novo jogo", self.confirm_new),
                                 ("Voltar", self.home)], False)

    def confirm_new(self):
        self.menu = ("Apagar o progresso atual?", [("Sim, começar do zero", self.new_game),
                                                   ("Voltar", self.home)], False)

    def new_game(self):
        cfg = self.p.get("cfg", {})
        self.p = fresh()
        self.p["cfg"] = cfg
        self.hp, self.en, self.tired, self.ending, self.dest = 100, 100, False, False, 1
        self.play()

    def leave(self):
        self.save()
        if WEB:
            self.menu = ("Jogo salvo! Pode fechar a aba", [("Voltar", self.home)], False)
        else:
            self.quit = True

    def end_credits(self):
        self.mode = "isle"
        self.say("Mar 3 liberado! Abra o MAPA")

    def main_menu(self):
        self.back = self.main_menu
        self.menu = ("Menu", [("Salvar", lambda: self.slots(True)), ("Carregar", lambda: self.slots(False)),
                     ("Configurações", self.options), ("Tela inicial", self.home),
                     ("Fechar", self.close)], False)

    def slots(self, saving):
        def use(n):
            data = load(n)
            if saving:
                self.say("Jogo salvo no slot " + n if self.save(n) else "Não foi possível salvar")
                self.close()
            elif data:
                self.p.update(data)
                self.hp, self.en, self.tired, self.menu = self.maxhp(), self.maxen(), False, None
                self.dest = min(self.p["isle"] + 1, 20)
                self.enter(self.p["isle"])
            else:
                self.say("Slot vazio")
        items = []
        for n in "123":
            d = load(n)
            info = "Nv %d  $%d" % (d["lvl"], d["money"]) if d else "vazio"
            items.append(("Slot %s: %s" % (n, info), lambda n=n: use(n)))
        self.menu = ("Salvar em" if saving else "Carregar", items + [("Voltar", self.back)], False)

    def burst(self, x, y, color, n=10):
        if self.cfg("efeitos"):
            for _ in range(n):
                a, v = random.random() * 6.28, random.uniform(20, 70)
                self.parts.append([x, y, math.cos(a) * v, math.sin(a) * v, random.uniform(.2, .5), color])
            del self.parts[:-80]

    def number(self, x, y, v, col):
        if self.cfg("numeros"):
            self.nums.append([x, y - 8, int(v), .7, col])
            del self.nums[:-12]

    def say(self, m): self.msg, self.msgt = m, 3

    def enter(self, isle):
        """isle 0-19 são ilhas; 20 é a arena do Boss do Mar."""
        p = self.p
        p["isle"], self.mode = isle, "isle"
        n = p["sea"] * 20 + min(isle, 19)
        self.theme, self.iname, self.biome = THEMES[isle % 5], ILHAS[isle % 5], (None, "palm")
        if p["sea"] == 1:
            d = MAR2[min(isle, 19)].split(";")
            self.iname, self.theme = d[0], (d[1], d[2], tuple(map(int, d[3].split(","))), d[4])
            self.biome = BIOMES[d[5]]
            if isle == 20:
                self.theme = ("Tentáculo", "kraken", (170, 60, 140), "KRAKEN")
        self.balls = []
        self.ehp, self.edmg = int(30 * 1.08 ** n), int(5 * 1.05 ** n)
        self.make_island(n, isle % 5)
        self.x, self.y, self.face = 170.0, 150.0, 1
        self.shots, self.enemies, self.spawn, self.cool, self.pcool, self.calm = [], [], 8, 0, 0, 0
        self.parts, self.nums, self.ghosts, self.dash, self.shake = [], [], [], 0, 0
        self.jdir, self.dcool = (0, 0), 0
        self.music("boss" if isle == 20 else ("caverna" if p["sea"] == 1 else "praia"))
        if isle == 20:
            self.add(True, gate=True)
            self.say("BOSS DO MAR %d!" % (p["sea"] + 1))
        else:
            for _ in range(5):
                self.add()
            self.add(True)
            self.say("Mar %d - Ilha %d: %s" % (p["sea"] + 1, isle + 1, self.iname))
        self.save()

    def make_island(self, n, th):
        rnd = random.Random(n + 7)
        ground = [(70, 160, 70), (120, 80, 75), (210, 170, 120), (105, 100, 125), (215, 230, 240)][th]
        ground = self.biome[0] or ground
        s = pygame.Surface((360, 225))
        a, b = rnd.random() * 6, rnd.random() * 6
        for y in range(225):
            for x in range(360):
                dx, dy = (x - 180) / 162, (y - 112) / 96
                d = math.hypot(dx, dy)
                ang = math.atan2(dy, dx)
                d += .07 * math.sin(ang * 5 + a) + .05 * math.sin(ang * 9 + b)
                col = ground if d < .82 else (235, 210, 140) if d < .97 else (130, 210, 220) if d < 1.05 else (55, 65, 135) if self.p["sea"] == 1 else (40, 110, 180)
                k = rnd.choice((-6, 0, 0, 0, 0, 5))
                s.set_at((x, y), tuple(max(0, min(255, c + k)) for c in col))
        self.bg = pygame.transform.scale2x(pygame.transform.scale2x(s))
        self.tuft = shade(ground, -35)
        self.last = (0, 0)
        self.deco = []
        for i in range(70):
            x, y = rnd.randint(90, 390), rnd.randint(75, 225)
            self.deco.append((self.biome[1] if i < 12 else "rock" if i < 22 else "tuft", x, y))

    def land(self, x, y):
        return ((x - 240) / 205) ** 2 + ((y - 150) / 122) ** 2 < 1

    def add(self, boss=False, gate=False):
        ang = random.random() * 6.28
        x, y = 240 + math.cos(ang) * 150, 150 + math.sin(ang) * 85
        if boss:
            x, y = 370, 130
        hp = 10000 if gate else self.ehp * (7 if boss else 1)
        dm = 200 if gate else self.edmg * (2 if boss else 1)
        self.enemies.append(dict(x=x, y=y, hp=hp, max=hp, dmg=dm, boss=boss, gate=gate,
                                 wind=0, cd=1, ice=0, flash=0,
                                 sp=3, use=0, rush=None, hitr=False))

    def money(self, v):
        v = int(v * (1 + .25 * self.card("Ganância")))
        self.p["money"] += v
        self.pops.append([v, 1.5])

    def hit(self, e, d):
        e["hp"] -= d
        e["flash"] = .12
        self.number(e["x"], e["y"], d, "y")
        self.burst(e["x"], e["y"], (255, 230, 120), 6)
        if e["hp"] <= 0:
            self.burst(e["x"], e["y"], self.theme[2], 24)
        if e["hp"] > 0 or e not in self.enemies:
            return
        self.enemies.remove(e)
        self.snd("morte_inimigo")
        p = self.p
        p["xp"] += e["max"]
        self.money(max(5, e["max"] // 2))
        while p["xp"] >= self.need():
            p["xp"] -= self.need()
            p["lvl"] += 1
            self.hp = self.maxhp()
            self.say("LEVEL %d!" % p["lvl"])
            self.snd("levelup")
            self.burst(self.x, self.y, (110, 200, 255), 35)
        if e["gate"]:
            self.balls = []
            self.ending = p["sea"] == 1
            if p["sea"] == p["unlocked"] and p["sea"] < 2:
                p["unlocked"] += 1
                self.say("Mar %d liberado! Abra o MAPA" % (p["unlocked"] + 1))
                self.snd("fanfarra")
            elif p["sea"] == 2:
                self.say("Você é o REI dos 3 mares!")
                self.snd("fanfarra")
        if e["boss"]:
            picks = random.sample(list(CARDS), 3)
            self.menu = ("Escolha 1 carta", [("%s Nv%d|%s" % (k, self.card(k) + 1, CARDS[k]),
                         lambda k=k: self.take(k)) for k in picks], True)
            self.snd("carta")
        self.save()

    def take(self, k):
        self.p["cards"][k] = self.card(k) + 1
        self.hp, self.menu = self.maxhp(), None
        self.snd("compra")
        self.save()
        if self.ending:
            self.ending, self.mode, self.ct = False, "credits", 0
            self.enemies, self.balls, self.shots = [], [], []
            self.fingers.clear()
            self.joy = (0, 0)
            self.music(None)

    def hurt(self, d):
        if self.dash > 0:
            return
        blocked = self.held("DEF") and self.en > 0 and self.mode == "isle"
        self.snd("defesa" if blocked else "dano", .8)
        self.shake = .2
        self.burst(self.x, self.y, (220, 60, 50), 8)
        d *= .92 ** self.card("Defesa")
        if blocked:
            d *= .2
            self.en -= 12
        self.hp -= d
        self.calm = 0
        self.number(self.x, self.y, d, "r")

    # menus
    def shop(self):
        p = self.p
        items = [("%s $%d" % (f, v[0]), lambda f=f: self.buy("fruit", f, FRUITS[f][0])) for f, v in list(FRUITS.items())[3 if p["sea"] else 0:None if p["sea"] else 3]]
        items += [("Lâmina do Mar $2500", lambda: self.buy("sword", 2, 2500)) if p["sea"] else
                  ("Espada $150", lambda: self.buy("sword", True, 150)),
                  ("Barco $300", lambda: self.buy("boat", True, 300)), ("Sair", self.close)]
        self.menu = ("Vendedor  (fruta = não nada!)", items, False)

    def buy(self, key, val, price):
        if self.p[key] == val:
            self.snd("click")
            return self.say("Você já tem isso")
        if self.p["money"] < price:
            self.snd("click")
            return self.say("Dinheiro insuficiente")
        self.p["money"] -= price
        self.p[key] = val
        self.say("Comprado!")
        self.snd("compra")
        self.save()

    def close(self): self.menu = None

    def map(self):
        def move(d):
            self.dest = (self.dest + d) % 21
            self.map()
        def sea():
            self.p["sea"] = (self.p["sea"] + 1) % (self.p["unlocked"] + 1)
            self.enter(0)
            self.map()
        name = "BOSS DO MAR" if self.dest == 20 else "Ilha %d" % (self.dest + 1)
        if self.p["sea"] == 1 and self.dest < 20:
            name = MAR2[self.dest].split(";")[0]
        self.menu = ("Mar %d > %s" % (self.p["sea"] + 1, name),
                     [("< Anterior", lambda: move(-1)), ("Próxima >", lambda: move(1)),
                      ("Ir ao Boss", lambda: move(20 - self.dest)), ("Trocar mar", sea),
                      ("OK: entre na água", self.close)], False)

    def rects(self):
        title, items, cards = self.menu
        if title == "":
            return [pygame.Rect(95, 66 + i * 24, 130, 22) for i in range(len(items))]
        if cards:
            return [pygame.Rect(14 + i * 100, 55, 92, 80) for i in range(len(items))]
        return [pygame.Rect(75, 30 + i * 23, 170, 22) for i in range(len(items))]

    # entrada
    def press(self, fid, x, y):
        if self.mode == "credits":
            if self.ct > 1.5:
                self.end_credits()
            return
        if self.menu:
            for r, (_, fn) in zip(self.rects(), self.menu[1]):
                if r.collidepoint(x, y):
                    self.snd("click")
                    return fn()
            return
        for name, (bx, by, br) in BTN.items():
            br *= self.big()
            if math.hypot(x - bx, y - by) <= br + 3:
                self.fingers[fid] = [name, x, y]
                return self.action(name)
        if x < W / 2:
            self.fingers[fid] = ["JOY", x, y]

    def held(self, name):
        keys = pygame.key.get_pressed()
        return any(f[0] == name for f in self.fingers.values()) or (name == "DEF" and keys[pygame.K_l])

    def action(self, a):
        if self.mode in ("title", "credits"):
            return
        if a == "MENU" and not self.menu:
            self.snd("click")
            return self.main_menu()
        if self.menu or self.en <= 0:
            return
        if a == "DASH" and self.mode == "isle" and self.dcool <= 0 and self.en >= 20:
            jx, jy = self.jdir if any(self.jdir) else (self.face, 0)
            self.dv, self.dash, self.dcool = (jx * 260, jy * 260), .18, .8
            self.en -= 20
            self.snd("dash")
        if a == "MAPA" and self.mode == "isle":
            self.snd("click")
            self.map()
        elif a == "USAR" and self.mode == "isle":
            if math.hypot(self.x - 140, self.y - 140) < 35:
                self.snd("click")
                self.shop()
            elif math.hypot(self.x - 300, self.y - 210) < 30:
                cid = "%d-%d" % (self.p["sea"], self.p["isle"])
                if cid not in self.p["chests"]:
                    self.p["chests"].append(cid)
                    self.money(self.ehp * 3)
                    self.snd("moeda")
                    self.save()
        elif a == "SOCO" and self.mode == "isle" and self.cool <= 0:
            self.cool = .3
            self.burst(self.x + self.face * 14, self.y, (255, 255, 255), 5)
            self.en -= 4
            self.snd("soco")
            for e in self.enemies[:]:
                if math.hypot(e["x"] - self.x, e["y"] - self.y) < (36 if e["boss"] else 24):
                    self.hit(e, int(self.dmg() * (2.2 if self.p["sword"] == 2 else 1.5 if self.p["sword"] else 1)))
        elif a == "PODER" and self.mode == "isle":
            f = self.p["fruit"]
            if not f:
                return self.say("Compre uma fruta no Vendedor")
            if self.pcool <= 0 and self.en >= 25:
                self.pcool = .8
                self.en -= 25
                self.snd("poder")
                near = min(self.enemies, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y), default=None)
                ang = math.atan2(near["y"] - self.y, near["x"] - self.x) if near else (0 if self.face > 0 else math.pi)
                self.shots.append([self.x, self.y, math.cos(ang) * 170, math.sin(ang) * 170, 1.2, f])

    # atualização
    def update(self, dt):
        self.t += dt
        self.msgt -= dt
        self.pops = [[v, t - dt] for v, t in self.pops if t > dt]
        if self.mode == "credits":
            self.ct += dt
            if self.ct > 23:
                self.end_credits()
            return
        if self.menu:
            return
        self.dash -= dt
        self.dcool -= dt
        self.shake -= dt
        for q in self.parts:
            q[0] += q[2] * dt
            q[1] += q[3] * dt
            q[4] -= dt
        for q in self.nums:
            q[1] -= 18 * dt
            q[3] -= dt
        self.parts = [q for q in self.parts if q[4] > 0]
        self.nums = [q for q in self.nums if q[3] > 0]
        self.ghosts = [[x, y, t - dt] for x, y, t in self.ghosts if t > dt]
        self.savet += dt
        if self.savet > 5:
            self.savet = 0
            self.save()
        k = pygame.key.get_pressed()
        jx = (k[pygame.K_d] or k[pygame.K_RIGHT]) - (k[pygame.K_a] or k[pygame.K_LEFT])
        jy = (k[pygame.K_s] or k[pygame.K_DOWN]) - (k[pygame.K_w] or k[pygame.K_UP])
        for f in self.fingers.values():
            if f[0] == "JOY":
                jx, jy = self.joy
        length = math.hypot(jx, jy)
        if length > 1:
            jx, jy = jx / length, jy / length
        tired = self.en <= 0 or getattr(self, "tired", False)
        self.tired = tired and self.en < self.maxen() * .5
        if self.tired:
            jx = jy = 0
            self.en += 14 * dt
        self.cool -= dt
        self.jdir = (jx, jy)
        self.pcool -= dt
        self.calm += dt
        if jx:
            self.face = 1 if jx > 0 else -1
        if self.mode == "sea":
            self.swim(dt, jx, jy)
        else:
            self.island(dt, jx, jy)
        self.en = min(self.en, self.maxen())
        if self.hp <= 0:
            self.snd("morte")
            self.p["money"] = int(self.p["money"] * .9)
            self.hp, self.en, self.tired = self.maxhp(), self.maxen(), False
            self.enter(self.p["isle"])
            self.say("Você morreu! -10% do dinheiro")

    def swim(self, dt, jx, jy):
        boat = self.p["boat"]
        self.x += jx * (90 if boat else 45) * dt
        self.y = max(60, min(130, self.y + jy * 40 * dt))
        moving = bool(jx or jy)
        if boat:
            self.en += 15 * dt
        else:
            if not self.tired:
                self.en += (-9 if moving else 7) * dt
            self.air = 1 if moving else self.air - .25 * dt
            if self.air <= 0:
                self.hp -= self.maxhp() * .15 * dt
        if self.x >= 400:
            self.enter(self.dest)
            self.dest = min(self.dest + 1, 20)
        elif self.x < 0:
            self.enter(self.p["isle"])

    def special(self, e, dt, ux, uy, d):
        """Chefes do Mar 2: investida, anel de energia ou invocação."""
        if e["rush"]:
            vx, vy, t = e["rush"]
            nx, ny = e["x"] + vx * dt, e["y"] + vy * dt
            if self.land(nx, ny):
                e["x"], e["y"] = nx, ny
            if not e["hitr"] and math.hypot(self.x - e["x"], self.y - e["y"]) < 26:
                e["hitr"] = True
                self.hurt(e["dmg"])
            e["rush"] = [vx, vy, t - dt] if t > dt else None
            return True
        if d < 130:
            e["sp"] -= dt
        if e["sp"] <= 0:
            e["sp"] = 4
            e["use"] += 1
            kind = (e["use"] if e["gate"] else self.p["isle"]) % 3
            if kind == 0:
                e["rush"], e["hitr"] = [ux * 200, uy * 200, .6], False
            elif kind == 1:
                for i in range(10):
                    a = i * .628
                    self.balls.append([e["x"], e["y"], math.cos(a) * 80, math.sin(a) * 80, 2, e["dmg"] * .5])
            else:
                for _ in range(2):
                    if len(self.enemies) < 8:
                        self.add()
        return False

    def test2(self):
        p = self.p
        p.update(sea=1, unlocked=max(p["unlocked"], 1), lvl=max(p["lvl"], 25), money=p["money"] + 5000)
        self.hp, self.en, self.menu, self.dest = self.maxhp(), self.maxen(), None, 1
        self.enter(0)

    def island(self, dt, jx, jy):
        for q in self.balls[:]:
            q[0] += q[2] * dt
            q[1] += q[3] * dt
            q[4] -= dt
            near = math.hypot(q[0] - self.x, q[1] - self.y) < 9
            if near:
                self.hurt(q[5])
            if near or q[4] <= 0:
                self.balls.remove(q)
        if self.dash > 0:
            self.x += self.dv[0] * dt
            self.y += self.dv[1] * dt
            if self.cfg("efeitos"):
                self.ghosts.append([self.x, self.y, .2])
        for q in self.shots:
            if random.random() < .4:
                self.burst(q[0], q[1], FRUITS[q[5]][2], 1)
        if not self.held("DEF"):
            sp = 60 * (1 + .1 * self.card("Veloz"))
            self.x += jx * sp * dt
            self.y += jy * sp * dt
            if not self.tired:
                self.en += 18 * dt
        else:
            self.en -= 10 * dt
        if not self.land(self.x, self.y):
            if self.p["boat"] or (self.p["sword"] and not self.p["fruit"]):
                self.mode, self.x, self.y, self.air = "sea", 5.0, 100.0, 1
                self.enemies, self.shots = [], []
                return
            self.x -= (self.x - 240) * .04
            self.y -= (self.y - 150) * .04
            self.say("Compre um barco (ou espada, sem fruta)")
        if self.calm > 4:
            self.hp = min(self.maxhp(), self.hp + self.maxhp() * .03 * dt)
        self.spawn -= dt
        if self.spawn <= 0 and self.p["isle"] < 20 and sum(not e["boss"] for e in self.enemies) < 5:
            self.spawn = 6
            self.add()
        for e in self.enemies:
            e["flash"] -= dt
            e["ice"] -= dt
            if e["ice"] > 0:
                continue
            dx, dy = self.x - e["x"], self.y - e["y"]
            d = math.hypot(dx, dy) or 1
            if e["boss"] and self.p["sea"] == 1 and self.special(e, dt, dx / d, dy / d, d):
                continue
            reach = 30 if e["boss"] else 16
            if e["wind"] > 0:
                e["wind"] -= dt
                if e["wind"] <= 0:
                    e["cd"] = 1.4
                    if d < reach + 6:
                        self.hurt(e["dmg"])
            elif d < reach:
                e["cd"] -= dt
                if e["cd"] <= 0:
                    e["wind"] = .6
            elif d < 90:
                e["x"] += dx / d * 28 * dt
                e["y"] += dy / d * 28 * dt
        for s in self.shots[:]:
            s[0] += s[2] * dt
            s[1] += s[3] * dt
            s[4] -= dt
            for e in self.enemies[:]:
                if math.hypot(e["x"] - s[0], e["y"] - s[1]) < (24 if e["boss"] else 11):
                    if s[5] == "Gelo" and not e["gate"]:
                        e["ice"] = 2
                    self.shots.remove(s)
                    self.hit(e, int(self.dmg() * FRUITS[s[5]][1] * (1 + .25 * self.card("Poder"))))
                    break
            else:
                if s[4] <= 0:
                    self.shots.remove(s)

    # desenho (canvas 640x360 = 2x a tela lógica; mundo com zoom 3x)
    def text(self, s, x, y, col="w", center=False):
        key = (s, col)
        if key not in txt:
            if len(txt) > 300:
                txt.clear()
            a, b = self.font.render(s, True, C[col]), self.font.render(s, True, C["k"])
            img = pygame.Surface((a.get_width() + 4, a.get_height() + 4), pygame.SRCALPHA)
            for off in ((0, 2), (4, 2), (2, 0), (2, 4)):
                img.blit(b, off)
            img.blit(a, (2, 2))
            txt[key] = img
        img = txt[key]
        self.scr.blit(img, (x * 2 - (img.get_width() // 2 if center else 0), y * 2))

    def bar(self, x, y, frac, color, w=84):
        self.scr.blit(blob(w, 6, (60, 50, 70)), (x * 2, y * 2))
        fill = int(w * max(0, min(1, frac)))
        if fill > 2:
            self.scr.blit(blob(fill, 6, color), (x * 2, y * 2))

    def put(self, img, x, y):
        self.scr.blit(img, (int(x - img.get_width() / 2), int(y - img.get_height() / 2)))

    def draw(self, scr):
        self.scr, p = scr, self.p
        if self.mode in ("title", "credits"):
            self.front()
            return self.overlay(scr)
        moved = math.hypot(self.x - self.last[0], self.y - self.last[1]) > .1
        self.last = (self.x, self.y)
        pose = ("punch" if self.cool > .12 else "dash" if self.dash > 0 else
                "walk%d" % (int(self.t * 10) % 4) if moved else "idle%d" % (int(self.t * 2) % 2))
        hero = sprite("h_" + pose)
        if self.face < 0:
            hero = pygame.transform.flip(hero, True, False)
        if self.mode == "sea":
            scr.fill((60, 70, 150) if p["sea"] == 1 else (40, 120, 195))
            for i in range(24):
                self.put(sprite("wave"), (i * 137 - self.x * 2 - self.t * 24) % 680 - 20, i * 61 % 360)
            y = self.y * 2 + math.sin(self.t * 5) * 4
            if p["boat"]:
                self.put(hero, 200, y - 26)
                self.put(sprite("boat", scale=1.5), 200, y + 10)
            else:
                sink = (1 - max(0, self.air)) * 16
                scr.blit(hero, (166, y - 24 + sink), (0, 0, hero.get_width(), 42))
                self.put(sprite("wave", scale=2), 200, y + 22 + sink)
                self.text("Continue nadando!" if self.air < .6 else "Parado = descansa", 160, 145, center=True)
            self.text("Distância: %d%%" % (self.x / 4), 160, 163, center=True)
        else:
            cx = max(0, min(266, self.x - 107))
            cy = max(0, min(180, self.y - 62))
            if self.shake > 0 and self.cfg("tremor"):
                cx, cy = cx + random.uniform(-2, 2), cy + random.uniform(-2, 2)
            def at(x, y):
                return (x - cx) * 3, (y - cy) * 3
            scr.blit(self.bg, (-int(cx * 3), -int(cy * 3)))
            things = []
            def add(img, x, y):
                sx, sy = at(x, y)
                if -100 < sx < 740 and -100 < sy < 460:
                    things.append((sy + img.get_height() / 2, len(things), img, sx, sy))
            for name, x, y in self.deco:
                if name == "tuft":
                    self.put(sprite(name, self.tuft), *at(x, y))
                else:
                    add(sprite(name, (200, 80, 90)), x, y)
            add(sprite("stall", scale=1.2), 112, 128)
            v = sprite("vendor")
            add(pygame.transform.scale(v, (v.get_width(), v.get_height() + int(math.sin(self.t * 3) * 3))), 141, 138)
            if "%d-%d" % (p["sea"], p["isle"]) not in p["chests"]:
                add(sprite("chest"), 300, 210)
            name, art, color, boss = self.theme
            for e in self.enemies:
                img = sprite(art, (70, 60, 100) if e["gate"] and p["sea"] != 1 else color, 2.3 if e["boss"] else 1)
                k = .09 * math.sin(self.t * 7 + e["x"] * .1) + (.22 if e["flash"] > 0 else 0) - (.2 if e["wind"] > 0 else 0)
                w, h = img.get_size()
                img = pygame.transform.scale(img, (int(w * (1 + k)), int(h * (1 - k))))
                if e["x"] > self.x:
                    img = pygame.transform.flip(img, True, False)
                hop = abs(math.sin(self.t * 5 + e["max"] + e["x"] * .05)) * 2
                add(img, e["x"], e["y"] + h * k / 6 - hop)
            for x, y, t in self.ghosts:
                g = hero.copy()
                g.set_alpha(int(t * 500))
                add(g, x, y)
            add(hero, self.x, self.y)
            if p["sword"]:
                add(sprite("sword"), self.x + self.face * (13 if self.cool > 0 else 8), self.y)
            for thing in sorted(things):
                self.put(*thing[2:])
            for q in self.balls:
                self.put(sprite("dot", (200, 60, 220), 2), *at(q[0], q[1]))
            for q in self.parts:
                self.put(sprite("dot", q[5]), *at(q[0], q[1]))
            for x, y, v, t, col in self.nums:
                sx, sy = at(x, y)
                self.text(str(v), sx / 2, sy / 2 - 12, col, True)
            self.text("Vendedor", (141 - cx) * 1.5, (138 - cy) * 1.5 - 32, "y", True)
            for e in self.enemies:
                x, y = at(e["x"], e["y"])
                top = y - (60 if e["boss"] else 28)
                if e["boss"]:
                    self.put(sprite("crown", scale=1.5), x, top)
                    self.text("BOSS DO MAR" if e["gate"] and p["sea"] != 1 else boss, x / 2, top / 2 - 22, "y", True)
                self.bar(x / 2 - 20, top / 2 - 10, e["hp"] / e["max"], C["r"], 40)
                if e["wind"] > 0 or (p["sea"] == 1 and e["boss"] and e["sp"] < .7):
                    self.text("!", x / 2 + 22, top / 2, "r", True)
            if self.held("DEF"):
                self.put(sprite("wave", scale=2), at(self.x, 0)[0], at(0, self.y)[1] - 36)
            for s in self.shots:
                self.put(sprite("fruit", FRUITS[s[5]][2], 1.5), *at(s[0], s[1]))
        self.bar(4, 4, self.hp / self.maxhp(), C["r"])
        self.text("%d/%d" % (max(0, self.hp), self.maxhp()), 92, 2)
        self.bar(4, 12, self.en / self.maxen(), C["y"])
        if self.tired:
            self.text("DESCANSANDO", 92, 11, "r")
        self.bar(4, 20, p["xp"] / self.need(), C["b"])
        self.text("Nv %d" % p["lvl"], 92, 20)
        self.put(sprite("coin"), 414, 18)
        self.text(str(p["money"]), 215, 4, "y")
        for i, (v, t) in enumerate(self.pops[-4:]):
            self.text("+%d" % v, 258, 4 + i * 10 + int(t * 4), "g")
        for name, (x, y, r) in BTN.items():
            r = int(r * self.big())
            self.put(blob(r * 2, r * 2, (200, 90, 60) if self.held(name) else (90, 75, 120), True), x * 2, y * 2)
            self.text(name, x, y - 4, center=True)
        self.put(blob(44, 44, (80, 100, 130), True), 80, 276)
        self.put(blob(18, 18, (220, 220, 230), True), 80 + self.joy[0] * 28, 276 + self.joy[1] * 28)
        self.overlay(scr)

    def scene(self):
        """Fundo animado da tela inicial e dos créditos."""
        if "sky" not in cache:
            col = pygame.Surface((1, 360))
            for y in range(360):
                col.set_at((0, y), (60 + y * 195 // 230, 40 + y * 130 // 230, 130 - y * 30 // 230) if y < 230
                           else (30, 150 - (y - 230) // 2, 200 - (y - 230) // 2))
            cache["sky"] = pygame.transform.scale(col, (640, 360))
        t, sky = self.t, cache["sky"]
        self.scr.blit(sky, (0, 0))
        self.put(sprite("dot", (255, 210, 90), 8), 500, 110)
        for i in range(3):
            self.put(blob(50, 14, (250, 225, 215), True), (i * 260 + t * 14) % 800 - 80, 40 + i * 45)
        self.put(sprite("kraken", (170, 60, 140), 2), 90, 260 + math.sin(t * 1.5) * 18)
        self.scr.blit(sky, (0, 290), (0, 290, 200, 70))
        for i in range(24):
            self.put(sprite("wave", scale=2), (i * 173 + t * 30) % 720 - 40, 250 + i * 47 % 105)
        self.put(blob(130, 30, (235, 205, 130), True), 530, 310)
        self.put(sprite("palm", scale=1.3), 600, 240)
        self.put(sprite("m", (150, 90, 50), 1.3), 475, 275 - abs(math.sin(t * 4)) * 14)
        self.put(sprite("h_walk%d" % (int(t * 8) % 4), scale=1.4), 535, 262)
        for i, (x, y) in enumerate(((60, 150), (120, 100), (520, 160), (585, 90), (40, 70))):
            self.put(sprite("fruit", list(FRUITS.values())[i][2], 1.4), x, y + math.sin(t * 2 + i) * 10)

    def front(self):
        self.scene()
        if self.mode == "credits":
            self.put(blob(220, 190, (50, 35, 70)), 320, 180)
            for i, line in enumerate(CREDITS):
                y = 170 - self.ct * 16 + i * 18
                if 6 < y < 165:
                    self.text(line, 160, y, "y" if i in (0, 5) else "w", True)
        elif self.menu and self.menu[0] == "":
            for i, ch in enumerate("MG FRUIT"):
                key = ("logo", i)
                if key not in cache:
                    f = pygame.font.Font(None, 110)
                    a = f.render(ch, True, C["y"] if i < 2 else C["w"])
                    b = f.render(ch, True, C["k"])
                    img = pygame.Surface((a.get_width() + 10, a.get_height() + 10), pygame.SRCALPHA)
                    for off in ((0, 5), (10, 5), (5, 0), (5, 10), (10, 10)):
                        img.blit(b, off)
                    img.blit(a, (5, 5))
                    cache[key] = img
                self.put(cache[key], 138 + i * 52, 66 + math.sin(self.t * 3 + i * .6) * 8)

    def overlay(self, scr):
        if self.menu:
            title, items, cards = self.menu
            if title:
                self.put(blob(308 if cards else 210, 170, (120, 80, 50)), 320, 184)
            self.text(title, 160, 30 if cards else 12, "y", True)
            for r, (label, _) in zip(self.rects(), items):
                scr.blit(blob(r.w, r.h, (90, 60, 110)), (r.x * 2, r.y * 2))
                lines = label.split("|")
                for i, line in enumerate(lines):
                    self.text(line, r.centerx, r.centery - 6 * len(lines) + i * 14, center=True)
        if self.msgt > 0:
            self.text(self.msg, 160, 167 if self.menu else 40, "w", True)

async def main():
    global SOUND_OK
    pygame.display.init()
    pygame.font.init()
    try:
        pygame.mixer.init(frequency=SR, size=-16, channels=1, buffer=512)
        build_audio()
        SOUND_OK = True
    except Exception as ex:
        print("audio indisponível:", ex)
    if "ANDROID_ARGUMENT" in os.environ:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((W * 2, H * 2) if WEB else (W * 3, H * 3))
    canvas, clock, game = pygame.Surface((W * 2, H * 2)), pygame.time.Clock(), Game()
    keys = {pygame.K_j: "SOCO", pygame.K_k: "PODER", pygame.K_e: "USAR", pygame.K_m: "MAPA", pygame.K_SPACE: "DASH", pygame.K_p: "MENU"}
    while True:
        dt = min(clock.tick(30 if not WEB else 60) / 1000, .05)
        sw, sh = screen.get_size()
        sc = min(sw / W, sh / H)
        ox, oy = (sw - W * sc) / 2, (sh - H * sc) / 2
        for e in pygame.event.get():
            if e.type in (pygame.QUIT, getattr(pygame, "APP_WILLENTERBACKGROUND", -1)):
                game.save()
                game.fingers.clear()
                if e.type == pygame.QUIT:
                    return
            elif e.type == pygame.KEYDOWN and e.key in keys:
                game.action(keys[e.key])
            elif e.type in (pygame.FINGERDOWN, pygame.FINGERMOTION, pygame.FINGERUP,
                            pygame.MOUSEBUTTONDOWN, pygame.MOUSEMOTION, pygame.MOUSEBUTTONUP):
                finger = e.type in (pygame.FINGERDOWN, pygame.FINGERMOTION, pygame.FINGERUP)
                if not finger and getattr(e, "touch", False):
                    continue
                fid = e.finger_id if finger else "mouse"
                px, py = (e.x * sw, e.y * sh) if finger else e.pos
                x, y = (px - ox) / sc, (py - oy) / sc
                if e.type in (pygame.FINGERDOWN, pygame.MOUSEBUTTONDOWN):
                    game.press(fid, x, y)
                elif e.type in (pygame.FINGERUP, pygame.MOUSEBUTTONUP):
                    if game.fingers.pop(fid, [""])[0] == "JOY":
                        game.joy = (0, 0)
                f = game.fingers.get(fid)
                if f and f[0] == "JOY":
                    dx, dy = (x - f[1]) / 16, (y - f[2]) / 16
                    n = max(1, math.hypot(dx, dy))
                    game.joy = (dx / n, dy / n)
        game.update(dt)
        if game.quit:
            pygame.quit()
            return
        game.draw(canvas)
        screen.fill((0, 0, 0))
        screen.blit(pygame.transform.scale(canvas, (int(W * sc), int(H * sc))), (ox, oy))
        pygame.display.flip()
        await asyncio.sleep(0)

if WEB:
    asyncio.ensure_future(main())
else:
    asyncio.run(main())
