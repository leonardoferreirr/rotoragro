# Conteúdo e seções do site. Lido pelo build.py (exec no mesmo espaço de nomes).

FONTES = [("Leve", "archivo-exp-300", 300), ("Txt", "archivo-300", 300), ("Txt", "archivo-500", 500)]
DRONES = json.loads((RAIZ / "_src/drones.json").read_text())
N_QUADROS = len(list((RAIZ / "assets/quadros/d").glob("*.webp")))


def tit(forte, leve="", tag="h2", cls="tit"):
    """Título no desenho do logo, sempre em duas linhas: a parte forte em cima e a leve embaixo, na cor de destaque."""
    t2 = f' <span class="t2 leve">{leve}</span>' if leve else ""
    return f'<{tag} class="{cls}"><span class="t1">{forte}</span>{t2}</{tag}>'


def foto(nome, alt, sizes, larguras=(480, 720), tipo="card", cls="", lazy=True, w=720, h=900):
    src = ", ".join(f"/assets/img/fotos/{nome}-{tipo}-{l}.webp {l}w" for l in larguras)
    return (f'<img class="{cls}" src="/assets/img/fotos/{nome}-{tipo}-{larguras[-1]}.webp" srcset="{src}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}"{" loading=lazy decoding=async" if lazy else ""}>')


def perguntas_html(faq, forte="Perguntas", leve="frequentes"):
    itens = "".join(f'<details class="pg"><summary><h3>{q}</h3><span class="pg__mais" aria-hidden="true"></span></summary><div class="pg__r"><p>{r}</p></div></details>' for q, r in faq)
    return f'<section class="secao secao--branca" id="perguntas"><div class="wrap estreito">{tit(forte, leve, cls="tit tit--1l")}<div class="pgs">{itens}</div></div></section>'


def video_fundo(cls=""):
    """Vídeo da lavoura: a capa entra como imagem (é o que pinta primeiro) e o vídeo só carrega depois do load."""
    return f'''<div class="vf {cls}" data-video-desk="/assets/video/lavoura-1600.mp4" data-video-cel="/assets/video/lavoura-vertical.mp4">
<picture><source media="(max-width:700px)" srcset="/assets/img/lavoura-inicio-vertical.webp"><img class="vf__capa" src="/assets/img/lavoura-inicio-1600.webp" width="1600" height="900" alt="" {"fetchpriority=high" if cls == "vf--abertura" else "loading=lazy decoding=async"}></picture>
<video class="vf__video" muted autoplay playsinline webkit-playsinline loop preload="none" disablepictureinpicture aria-hidden="true"></video></div>'''


def chamada(forte, leve, texto, contexto):
    return f'''<section class="chamada" id="contato">{video_fundo("vf--chamada")}<div class="chamada__veu"></div><div class="wrap chamada__in">
{tit(forte, leve)}<p>{texto}</p>
<div class="ctas">{btn("Chamar no WhatsApp", zap_link(contexto), "lima", "zap")}</div></div></section>'''


# ------------------------------------------------------------------ conteúdo
REVENDA = "de qualquer revenda" if ATENDE_QUALQUER_REVENDA else ""
SERVICOS = [
    ("oficina", "Drone que não liga ou não voa direito", "Motores, controladores, placas, GPS, radar e braços. Primeiro a gente acha a causa, depois troca a peça.", "/manutencao-de-drones-agricolas", "Técnico consertando o motor de um drone agrícola na bancada da oficina"),
    ("bateria", "Bateria que dura pouco", "Teste de saúde, equilíbrio entre as células e avaliação de bateria estufada ou com erro no aplicativo.", "/conserto-de-bateria-de-drone", "Bateria de drone agrícola sendo testada com multímetro"),
    ("bicos", "Pulverização falhando", "Bicos, bomba, mangueiras, medidor de vazão e calibração para a calda cair na dose certa.", "/manutencao-de-drones-agricolas", "Bicos de um drone agrícola pulverizando sobre a lavoura"),
    ("helice", "Hélices e peças quebradas", "Troca de hélices, braços, trem de pouso e peças danificadas em queda ou no transporte.", "/manutencao-de-drones-agricolas", "Técnico trocando a hélice de um drone agrícola"),
    ("diagnostico", "Diagnóstico antes do conserto", "Você recebe o que foi encontrado e o orçamento antes de autorizar qualquer serviço.", "/#como", "Diagnóstico de drone agrícola no computador da oficina"),
    ("capa", "Revisão antes da safra", "Checagem completa na entressafra, para o drone não parar no meio da aplicação.", "/#revisao", "Drone agrícola pulverizando a lavoura de soja"),
]
PASSOS = [
    ("Você chama no WhatsApp", "Conte o modelo do drone e o que está acontecendo. Se puder, mande um vídeo ou a foto do erro no aplicativo."),
    ("Diagnóstico e orçamento", "A gente encontra o defeito e envia o orçamento. Nada é consertado sem a sua aprovação."),
    ("Conserto e teste", "Trocamos o que precisa e testamos o drone e as baterias antes de devolver."),
    ("Volta para o campo", "O drone sai testado e pronto para aplicar, com a lista do que foi feito."),
]
SINAIS = [("A autonomia cai.", "O drone cobre menos hectares com a mesma carga."),
          ("A bateria estufa.", "Carcaça inchada ou com trinca não volta para o campo."),
          ("As células desequilibram.", "O aplicativo mostra diferença de tensão entre elas ou avisa erro de bateria.")]

def junta(itens):
    return itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + " e " + itens[-1]


FAQ_HOME = [
    ("Vocês atendem drone comprado em qualquer revenda?", "Sim. A Rotor Agro faz a manutenção de drones agrícolas de qualquer revenda. O que importa é o modelo, não onde ele foi comprado."),
    ("Quais drones vocês consertam?", "Drones de pulverização DJI Agras (" + junta([m.replace("DJI Agras ", "") for m in MODELOS if m.startswith("DJI")]) + ") e XAG (" + junta([m.replace("XAG ", "") for m in MODELOS if m.startswith("XAG")]) + "), além das baterias e dos carregadores desses modelos."),
    ("Quanto custa o conserto de um drone agrícola?", "Depende do defeito e das peças. Por isso o primeiro passo é o diagnóstico: você recebe o que foi encontrado e o orçamento, e decide se o conserto vale a pena antes de qualquer serviço."),
    ("Meu drone deu erro no aplicativo. O que eu faço?", "Fotografe a mensagem de erro, não insista no voo e chame no WhatsApp com o modelo do drone. Com a foto do erro e um vídeo do problema, a gente orienta o próximo passo e diz se o drone precisa vir para a oficina."),
    ("O orçamento sai antes do conserto?", "Sim. Primeiro vem o diagnóstico, depois o orçamento. O conserto só começa com a sua aprovação."),
    ("Quanto tempo demora?", "Depende do defeito e da peça. O prazo é informado junto com o orçamento, antes de você aprovar o serviço."),
    ("Vocês consertam bateria de drone agrícola?", "Sim. Testamos a saúde da bateria, o equilíbrio entre as células e o histórico de ciclos, e dizemos se o reparo compensa ou se é hora de trocar."),
    ("Quando é melhor fazer a revisão do drone?", "Na entressafra, antes de começarem as aplicações. Drone que voa muitas horas por dia também pede uma revisão no meio da safra."),
    ("Vocês atendem drones de outros estados?", "Sim. A Rotor Agro atende todo o Brasil. Chame no WhatsApp para combinar como o drone e as baterias chegam até a oficina e voltam para você."),
]

P = type("Perguntas", (dict,), {"__missing__": lambda self, k: next(x for x in FAQ_HOME if x[0].startswith(k))})()


def abertura():
    """O vídeo fica preso na tela e, no scroll, as frases aparecem por cima; no fim ele encolhe e vira um quadro."""
    return f'''<section class="abertura" aria-labelledby="h1"><div class="palco">
<div class="palco__quadro"><div class="vf vf--abertura" data-quadros-d="/assets/quadros/d/" data-quadros-m="/assets/quadros/m/" data-n="{N_QUADROS}">
<picture><source media="(max-width:700px)" srcset="/assets/img/lavoura-inicio-vertical.webp"><img class="vf__capa" src="/assets/img/lavoura-inicio-1600.webp" width="1600" height="900" alt="" fetchpriority="high"></picture>
<canvas class="vf__tela" aria-hidden="true"></canvas></div><div class="palco__veu"></div></div>
<div class="wrap fase fase--1">
<h1 id="h1" class="h1"><span class="l1">Manutenção de drones agrícolas</span> <span class="l2 leve">e baterias</span></h1>
<div class="fase__base"><p class="lead">Drone de pulverização parado no meio da safra custa caro. A Rotor Agro atende todo o Brasil: encontra o defeito, passa o orçamento antes de mexer e devolve o drone pronto para voar.</p>
<div class="ctas">{btn("Chamar no WhatsApp", zap_link("abertura"), "lima", "zap")}{btn("Ver os serviços", "#servicos", "linha")}</div></div>
</div>
<div class="wrap fase fase--2" aria-hidden="true"><p class="frase"><span class="l1">Drone parado na safra</span> <span class="l2 leve">é prejuízo todo dia.</span></p></div>
<div class="wrap fase fase--3" aria-hidden="true"><p class="frase"><span class="l1">Antes de trocar qualquer peça,</span> <span class="l2 leve">a gente descobre o defeito.</span></p>
<ul class="fatos fase__base"><li>Orçamento antes do conserto</li><li>Drone de qualquer revenda</li><li>Atendimento em todo o Brasil</li></ul></div>
</div></section>'''


def servicos():
    cards = "".join(f'''<a class="card" href="{u}" style="--i:{i}"><div class="card__foto">{foto(n, alt, "(max-width:900px) 88vw, 300px")}</div>
<div class="card__txt"><h3>{t}</h3><p>{d}</p><span class="card__mais">Saber mais {SETA}</span></div></a>''' for i, (n, t, d, u, alt) in enumerate(SERVICOS))
    return f'''<section class="secao" id="servicos"><div class="wrap servicos">
<div class="servicos__tit">{tit("O que a gente", "conserta", cls="tit tit--1l")}<p class="sub">Assistência técnica para drone, bateria e sistema de pulverização{", " + REVENDA if REVENDA else ""}. Você manda o problema e a gente diz o que é.</p>{btn("Falar com a oficina", zap_link("servicos"), "escuro", "zap")}</div>
<div class="pilha">{cards}</div></div></section>'''


def como():
    itens = "".join(f'''<li class="passo rv" style="--i:{i}"><div class="passo__o">{o_helice(-i * 45, "passo__svg")}</div><span class="passo__n">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(PASSOS))
    return f'''<section class="secao paralaxe como" id="como"><div class="paralaxe__foto">{foto("oficina", "", "100vw", (900, 1600), "largo", w=1600, h=1000)}</div><div class="paralaxe__veu"></div>
<div class="wrap como__in">{tit("Do chamado", "à entrega", cls="tit tit--1l")}<ol class="passos">{itens}</ol></div></section>'''


def bateria3d(titulo=True):
    """A bateria em 3D: desenho técnico que vira peça sólida no scroll, com os rótulos do que o teste olha."""
    lis = "".join(f'<li class="rv" style="--i:{i}"><span>0{i + 1}</span><div><b>{t}</b> {d}</div></li>' for i, (t, d) in enumerate(SINAIS))
    rot = [("leds", "Indicadores de carga"), ("celulas", "Células"), ("conector", "Conector"), ("carcaca", "Carcaça")]
    return f'''<section class="b3d" id="baterias"><div class="wrap b3d__cab">{tit("Bateria é a peça", "que mais se gasta") if titulo else ""}
<p class="sub sub--centro">Cada carga consome um pouco das células. Antes de comprar uma bateria nova, vale testar a que você tem. Três sinais de que ela está no fim:</p></div><div class="wrap b3d__in">
<div class="b3d__palco"><canvas class="b3d__tela" aria-label="Bateria de drone agrícola em 3D, desenhada como projeto técnico e depois montada" role="img"></canvas>
{"".join(f'<span class="b3d__rot" data-k="{k}"><i></i>{t}</span>' for k, t in rot)}
<img class="b3d__reserva" src="/assets/img/fotos/bateria-card-720.webp" width="720" height="900" alt="Bateria de drone agrícola em teste na oficina" loading="lazy" decoding="async"></div>
<div class="b3d__txt"><ul class="sinais">{lis}</ul>
<div class="ctas">{btn("Testar minhas baterias", zap_link("baterias"), "lima", "zap")}{btn("Como é o teste", "/conserto-de-bateria-de-drone", "linha")}</div></div>
</div></section>'''


def revisao():
    return f'''<section class="faixa paralaxe" id="revisao"><div class="paralaxe__foto">{foto("bicos", "", "100vw", (900, 1600), "largo", w=1600, h=1000)}</div><div class="faixa__veu"></div>
<div class="wrap faixa__in">{tit("Revisão", "antes da safra", cls="tit tit--1l")}
<p class="sub sub--centro">Na entressafra o drone está parado e a revisão não atrapalha o trabalho. É a hora de trocar o que está gasto, calibrar a pulverização e testar as baterias.</p>
<div class="ctas">{btn("Agendar a revisão", zap_link("revisao"), "lima", "zap")}</div></div></section>'''


def modelos():
    cards = "".join(f'''<figure class="dr"><div class="dr__foto"><img src="/assets/img/drones/{d['slug']}.webp" width="720" height="540" alt="Drone {e(d['nome'])}" loading="lazy" decoding="async"></div>
<figcaption><b>{e(d['nome'].split(' ', 1)[1] if d['nome'].startswith('DJI') else d['nome'].split(' ', 1)[1])}</b><span>{'DJI' if d['nome'].startswith('DJI') else 'XAG'}</span></figcaption></figure>''' for d in DRONES if d["slug"] != "agras-t50-voo")
    outros = [m for m in MODELOS if not any(m.endswith(d["nome"].split(" ", 1)[1]) for d in DRONES)]
    return f'''<section class="secao" id="modelos"><div class="wrap">{tit("Drones que", "a gente atende")}
<p class="sub sub--centro">Drones de pulverização da DJI e da XAG{", " + REVENDA if REVENDA else ""}, com as baterias e os carregadores de cada modelo. Também atendemos {", ".join(outros[:-1])} e {outros[-1]}.</p>{mods_html()}</div>
<div class="vitrine" aria-label="Fotos de alguns drones atendidos"><div class="vitrine__trilho"><div class="vitrine__grupo">{cards}</div><div class="vitrine__grupo" aria-hidden="true">{cards}</div></div></div></section>'''


def home():
    corpo = abertura() + servicos() + como() + bateria3d() + revisao() + modelos() + perguntas_html(FAQ_HOME) + chamada(
        "Mande o modelo", "e o problema", "No WhatsApp a gente responde com o próximo passo e o orçamento.", "final")
    lds = ld(site_ld()) + ld(faq_ld(FAQ_HOME)) + ld(servico_ld("Manutenção de drones agrícolas e baterias", "/", DESC_ORG))
    return pagina("Assistência técnica de drones agrícolas | Rotor Agro",
                  "Oficina de manutenção de drones agrícolas DJI Agras e XAG e de baterias, com atendimento em todo o Brasil. Diagnóstico e orçamento antes do conserto.",
                  corpo, "/", lds, classe="home", preload='<link rel="preload" as="image" href="/assets/img/lavoura-inicio-1600.webp" media="(min-width:701px)" fetchpriority="high"><link rel="preload" as="image" href="/assets/img/lavoura-inicio-vertical.webp" media="(max-width:700px)" fetchpriority="high">')


# ------------------------------------------------------------------ páginas de serviço
def cabeca(forte, leve, lead, contexto, migalha, imagem, alt, meio=None):
    degrau = f'<a href="{meio[1]}">{meio[0]}</a><span aria-hidden="true">/</span>' if meio else ""
    return f'''<section class="cabeca"><div class="cabeca__foto">{foto(imagem, alt, "(max-width:900px) 100vw, 50vw", (900, 1600), "largo", lazy=False, w=1600, h=1000)}</div><div class="cabeca__veu"></div>
<div class="wrap cabeca__in"><nav class="migalha" aria-label="Você está em"><a href="/">Início</a><span aria-hidden="true">/</span>{degrau}<span>{migalha}</span></nav>
{tit(forte, leve, "h1", "h1")}<p class="lead">{lead}</p>
<div class="ctas">{btn("Chamar no WhatsApp", zap_link(contexto), "lima", "zap")}</div></div></section>'''


def lista_blocos(itens, cls="blocos"):
    return f'<div class="{cls}">' + "".join(f'<div class="bloco rv" style="--i:{n}"><span class="bloco__ic">{icone(i)}</span><h3>{t}</h3><p>{d}</p></div>' for n, (i, t, d) in enumerate(itens)) + "</div>"


DEFEITOS_DRONE = [
    ("drone", "Drone que não arma ou não decola", "Erro de motor, de controlador ou de sensor que impede a decolagem."),
    ("motor", "Motor com barulho ou vibração", "Rolamento gasto, eixo empenado ou hélice desbalanceada."),
    ("placa", "Erro de placa ou de comunicação", "Falha de controlador, de cabo ou de conector depois de chuva, poeira ou queda."),
    ("campo", "GPS, RTK ou radar com erro", "Drone que perde posição, não segue o terreno ou avisa falha de sensor."),
    ("bico", "Aplicação irregular", "Bico entupido, bomba fraca, vazamento ou medidor de vazão fora de calibração."),
    ("helice", "Peças quebradas", "Braço, hélice, trem de pouso e carenagem danificados em queda ou no transporte."),
]
FAQ_DRONE = [
    ("Vocês consertam drone que caiu?", "Sim. Depois de uma queda a gente avalia estrutura, braços, motores, placas e sensores e passa o orçamento antes de consertar."),
    ("O drone precisa ir até a oficina?", "Para o diagnóstico completo, sim. Atendemos todo o Brasil: chame no WhatsApp para combinar como o drone chega até a oficina e volta para você."),
    ("Vocês consertam drone com erro de GPS, RTK ou radar?", "Sim. Erro de posição, de radar ou de sensor entra no diagnóstico: a gente encontra a causa, que pode ser peça, cabo, conector ou calibração, e passa o orçamento antes de consertar."),
    ("Vocês calibram a pulverização?", "Sim. Bicos, bomba, mangueiras e medidor de vazão são conferidos e calibrados para a calda cair na dose certa."),
    *(P[q] for q in ("Vocês atendem drone comprado", "Quanto custa", "O orçamento sai", "Quanto tempo")),
]


def pag_drone():
    corpo = cabeca("Manutenção de", "drones agrícolas", f"Conserto de drones de pulverização DJI Agras e XAG{', ' + REVENDA if REVENDA else ''}, com atendimento em todo o Brasil. Diagnóstico primeiro, orçamento antes de mexer e teste antes de devolver.", "pagina-drone", "Manutenção de drones agrícolas", "oficina", "Bancada da oficina com um drone agrícola em conserto")
    corpo += f'''<section class="secao"><div class="wrap">{tit("Os defeitos que mais", "chegam na oficina")}{lista_blocos(DEFEITOS_DRONE)}
<p class="sub sub--centro guias-sub">O que conferir no campo antes de chamar a oficina:</p>{guias_pills()}</div></section>'''
    corpo += f'''<section class="secao secao--branca"><div class="wrap">{tit("Manutenção", "por modelo")}<p class="sub sub--centro">Cada drone tem as suas peças, a sua bateria e os seus erros. Veja o que a gente revisa em cada modelo.</p>{mods_html()}</div></section>'''
    corpo += como() + revisao() + perguntas_html(FAQ_DRONE) + chamada("Seu drone", "está parado?", "Mande o modelo e o que está acontecendo. Um vídeo do erro já ajuda no diagnóstico.", "pagina-drone-final")
    desc = "Conserto e manutenção de drones de pulverização DJI Agras e XAG para todo o Brasil: motores, placas, GPS, radar, bicos e peças. Orçamento antes do serviço."
    lds = ld(servico_ld("Manutenção de drones agrícolas", "/manutencao-de-drones-agricolas", desc)) + ld(faq_ld(FAQ_DRONE)) + ld(migalhas_ld([("Início", "/"), ("Manutenção de drones agrícolas", "/manutencao-de-drones-agricolas")]))
    return pagina("Conserto de drone agrícola DJI Agras e XAG | Rotor Agro", desc, corpo, "/manutencao-de-drones-agricolas", lds)


TESTE_BATERIA = [
    ("bateria", "Saúde da bateria", "Quanto da capacidade original ela ainda guarda, em porcentagem."),
    ("placa", "Equilíbrio entre as células", "Diferença de tensão entre as células, que é o que costuma gerar erro no aplicativo."),
    ("diagnostico", "Histórico de ciclos", "Quantas cargas ela já fez, para saber quanto ainda falta para o fim da vida útil."),
    ("garantia", "Carcaça e conectores", "Inchaço, trinca, conector queimado ou com folga, que são riscos no campo."),
]
FAQ_BATERIA = [
    ("Bateria estufada tem conserto?", "Na maioria dos casos, não vale o risco. A bateria estufada deve sair de uso. A gente avalia e orienta o descarte correto. Veja <a href=\"/bateria-de-drone-estufada\">o que fazer com bateria estufada</a>."),
    ("Quanto dura uma bateria de drone agrícola?", "Depende do modelo e do uso. Na DB1560 e na DB800, a DJI dá garantia de 1.500 ciclos ou 12 meses, o que vier primeiro. O teste mostra quanto da vida útil ainda resta na sua."),
    ("Vocês testam o carregador também?", "Sim. Carregador com defeito encurta a vida da bateria, então ele entra no teste quando você manda junto."),
    ("Bateria de drone com erro no aplicativo tem conserto?", "Depende da causa. Diferença de tensão entre as células, conector com mau contato e falha de comunicação podem ter solução. Célula danificada e bateria estufada devem sair de uso. O teste mostra qual é o caso antes de você gastar com o conserto."),
    ("Como guardar a bateria do drone na entressafra?", "Em local seco, entre -20 e 40 °C, fora do drone e sem deixar a bateria totalmente vazia. A DJI recomenda uma carga e descarga completa pelo menos a cada 3 meses, e a garantia cai se a bateria ficar 5 meses ou mais parada. Antes de voltar ao campo, vale testar a saúde e o equilíbrio das células."),
    *(P[q] for q in ("Vocês consertam bateria", "O orçamento sai")),
]


def pag_bateria():
    corpo = cabeca("Teste e conserto de", "bateria de drone", "Antes de comprar uma bateria nova, descubra quanto ainda resta da que você tem. Teste de saúde, equilíbrio das células e avaliação de bateria com erro.", "pagina-bateria", "Bateria de drone", "bateria", "Bateria de drone agrícola sendo testada com multímetro")
    corpo += f'''<section class="secao"><div class="wrap">{tit("O que o teste", "mostra")}{lista_blocos(TESTE_BATERIA, "blocos blocos--4")}</div></section>'''
    corpo += bateria3d(titulo=True) + perguntas_html(FAQ_BATERIA) + chamada("Baterias", "durando pouco?", "Mande quantas baterias são e o modelo do drone. A gente combina o teste.", "pagina-bateria-final")
    desc = "Teste e conserto de bateria de drone agrícola DJI Agras e XAG para todo o Brasil: saúde, equilíbrio das células, ciclos, carregador e bateria com erro."
    lds = ld(servico_ld("Teste e conserto de bateria de drone agrícola", "/conserto-de-bateria-de-drone", desc)) + ld(faq_ld(FAQ_BATERIA)) + ld(migalhas_ld([("Início", "/"), ("Bateria de drone", "/conserto-de-bateria-de-drone")]))
    return pagina("Teste e conserto de bateria de drone agrícola | Rotor Agro", desc, corpo, "/conserto-de-bateria-de-drone", lds)


# ------------------------------------------------------------------ páginas por modelo
# Números da ficha técnica oficial de cada fabricante, conferidos em 04/12/2026: DJI em ag.dji.com/pt-br/<modelo>/specs,
# XAG em xa.com/en/<modelo>/<modelo>specs e na página do produto (ciclos e aviso de bateria). Nada aqui vem de revendedor.
def faq_revenda(m):
    nome, curto = m["nome"], m["curto"]
    if ATENDE_QUALQUER_REVENDA:
        return (f"Vocês consertam {nome} comprado em qualquer revenda?", f"Sim. O que importa é o modelo, não onde o drone foi comprado. A Rotor Agro atende {curto} de todo o Brasil.")
    return (f"Vocês atendem {nome} de outros estados?", f"Sim. A Rotor Agro atende {curto} de todo o Brasil. Chame no WhatsApp para combinar como o drone chega até a oficina e volta para você.")


MODPAG = [
    {"id": "t100", "nome": "DJI Agras T100", "curto": "T100", "rota": "/manutencao-dji-agras-t100",
     "capa": ("diagnostico", "Diagnóstico de drone agrícola no computador da oficina"),
     "foto": None,
     "fonte": "https://ag.dji.com/pt-br/t100/specs",
     "lead": "Conserto, revisão e teste de bateria do T100{rev}, com atendimento em todo o Brasil. Drone desse porte parado pesa na safra: a gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T100 para todo o Brasil: motores, radares, bombas, bicos e bateria DB2160. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores e hélices de 62 polegadas", "Ruído, vibração e folga. Num drone que decola com até 175 kg, hélice trincada ou desbalanceada sobrecarrega motor e controlador."),
         ("campo", "Radares, laser e visão", "Radar frontal, inferior e traseiro, radar laser e visão quádrupla: erro de sensor, terreno mal acompanhado ou obstáculo não detectado."),
         ("bico", "Bombas e bicos", "As 2 bombas de acionamento magnético e os bicos de pulverização: vazão fraca, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria DB2160 e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador C12000 quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "75 kg na versão de pulverização com 2 bicos e até 175 kg na decolagem, ao nível do mar"),
         ("Motores", "Estator de 155 × 16 mm e 60 rpm/V"),
         ("Hélices", "62 polegadas, em compósito de fibra de carbono"),
         ("Tanque", "100 litros para pulverização e 150 litros para dispersão de grânulos"),
         ("Bombas", "2, de acionamento magnético: até 30 L/min com 2 bicos e 40 L/min com 4"),
         ("Bicos", "2 LX07550SX, com opção de 4 e de bico de névoa LX09510DX"),
         ("Gota", "De 50 a 500 μm"),
         ("Radar e visão", "Radar frontal, inferior e traseiro, radar laser e visão quádrupla, com alcance de até 60 m"),
         ("Bateria", "DB2160, com cerca de 14,7 kg, ou DB2212, com cerca de 15 kg, as duas com 41.000 mAh e 52 V"),
         ("Carga da bateria", "De 8 a 9 minutos, de 30% a 95%, no carregador C12000 ou no gerador D14000iE"),
         ("Controle", "Tela sensível ao toque de 7 polegadas"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T100?", "A DJI lista duas baterias de voo inteligente para o T100: a DB2160, com 41.000 mAh, 52 V e cerca de 14,7 kg, e a DB2212, com 41.000 mAh, 52 V e cerca de 15 kg. No carregador C12000 ou no gerador D14000iE, a DB2160 vai de 30% a 95% em 8 a 9 minutos."),
         ("O T100 está com erro de radar ou não desviou de um obstáculo. O que pode ser?", "Sujeira ou dano no radar, no radar laser ou nas câmeras, cabo ou conector com falha, ou problema de calibração. A DJI lembra que o sistema precisa de luz adequada para enxergar, não desvia de objetos em movimento e que fio e estai de poste devem ser marcados como obstáculo no aplicativo. No diagnóstico a gente encontra a causa e passa o orçamento antes de consertar. Veja também o <a href=\"/drone-agricola-com-erro-de-radar\">guia de erro de radar</a>."),
         ("A bateria do T100 é a mesma do T50?", "Não. O T50 usa a DB1560, com 30.000 mAh e cerca de 12,1 kg. O T100 usa a DB2160 ou a DB2212, as duas com 41.000 mAh e perto de 15 kg. Antes de comprar bateria, confira o modelo no rótulo."),
     ]},
    {"id": "t50", "nome": "DJI Agras T50", "curto": "T50", "rota": "/manutencao-dji-agras-t50",
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "foto": ("agras-t50", "DJI Agras T50 pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t50/specs", "bat": True,
     "lead": "Conserto, revisão e teste de bateria do T50{rev}, com atendimento em todo o Brasil. A gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T50 para todo o Brasil: motores, radar, bombas, aspersores e bateria DB1560. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "8 motores e 8 hélices", "Ruído, vibração e folga nos rotores. Hélice trincada ou fora de balanço força o motor e o controlador."),
         ("campo", "Radar e visão binocular", "Radar dianteiro, radar traseiro e câmeras: erro de sensor, falha no acompanhamento de terreno ou no desvio de obstáculo."),
         ("bico", "Bombas e aspersores", "As 2 bombas de acionamento magnético e os aspersores centrífugos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria DB1560 e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador C10000 quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "39,9 kg sem bateria e 52 kg com bateria"),
         ("Motores", "8, com estator de 100 × 33 mm, 48 rpm/V e 4.000 W por rotor"),
         ("Hélices", "8, de 54 polegadas, em fibra de carbono com nylon"),
         ("Tanque", "40 litros para pulverização e 75 litros para dispersão de grânulos"),
         ("Bombas", "2, de acionamento magnético: até 16 L/min com 2 aspersores e 24 L/min com 4"),
         ("Aspersores", "2 centrífugos LX8060SZ, com kit opcional de 4"),
         ("Gota", "De 50 a 500 μm"),
         ("Radar e visão", "Radar de matriz de fase dianteiro e traseiro e visão binocular de 0,5 a 29 m"),
         ("Bateria", "DB1560, com 30.000 mAh, 52,22 V e cerca de 12,1 kg"),
         ("Carregador", "C10000, que carrega uma DB1560 em 9 a 12 minutos"),
         ("Controle", "RM700B, com tela de 7,02 polegadas"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T50?", "É a bateria de voo inteligente DB1560, com 30.000 mAh, 52,22 V e cerca de 12,1 kg. Segundo a DJI, o carregador C10000 carrega uma DB1560 por completo em 9 a 12 minutos. Pelo guia da bateria da DJI, a mesma DB1560 também é compatível com o T40, o T30, o T25 e o T20P."),
         ("O T50 está com erro de radar ou de visão. O que pode ser?", "Sujeira ou dano no sensor, cabo ou conector com falha, ou problema de calibração. A DJI lembra que a visão binocular precisa estar limpa e sem obstrução para funcionar. No diagnóstico a gente encontra a causa e passa o orçamento antes de consertar. Veja também o <a href=\"/drone-agricola-com-erro-de-radar\">guia de erro de radar</a>."),
         ("Quantas cargas a bateria do T50 aguenta?", "A DJI dá garantia de 1.500 ciclos ou 12 meses para a DB1560, o que vier primeiro, e a garantia cai se a bateria ficar 5 meses ou mais sem carregar nem descarregar. Quanto ela dura de verdade depende do uso, da temperatura e de como é carregada e guardada. O teste mede quanto da capacidade original ainda resta e se as células estão equilibradas, que é o que mostra se ela aguenta mais uma safra."),
     ]},
    {"id": "t40", "nome": "DJI Agras T40", "curto": "T40", "rota": "/manutencao-dji-agras-t40",
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "foto": None,
     "fonte": "https://www.dji.com/br/t40/specs", "bat": True,
     "lead": "Motores, radares, pulverização e bateria do T40{rev}, com atendimento em todo o Brasil. Diagnóstico primeiro, orçamento antes de qualquer serviço e teste antes de devolver.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T40 para todo o Brasil: motores, radares, bombas, aspersores e bateria do T40. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "8 motores e 8 hélices", "Barulho, vibração e folga. Hélice de 54 polegadas trincada ou desbalanceada sobrecarrega o motor."),
         ("campo", "Radares e visão binocular", "Radar omnidirecional na frente e radar traseiro e inferior: erro de sensor, terreno mal acompanhado ou obstáculo não detectado."),
         ("bico", "Bombas e aspersores", "As 2 bombas de acionamento magnético e os 2 aspersores centrífugos: vazão fraca, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria do T40", "Saúde, equilíbrio das células, carcaça e conector. Bateria que perdeu capacidade encurta cada voo."),
         ("placa", "Placas, cabos e conectores", "Erro de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem danificados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "38 kg sem bateria e 50 kg com bateria"),
         ("Motores", "8, com estator de 100 × 33 mm, 48 rpm/V e 4.000 W por rotor"),
         ("Hélices", "8, de 54 polegadas"),
         ("Tanque", "40 litros para pulverização e 70 litros para dispersão de grânulos"),
         ("Bombas", "2, de acionamento magnético, até 6 L/min cada uma"),
         ("Aspersores", "2 centrífugos LX8060SZ; não aceita o kit de 4"),
         ("Gota", "De 50 a 300 μm"),
         ("Radar e visão", "Radar omnidirecional RD2484R, radar traseiro e inferior RD2484B e visão binocular de 0,4 a 25 m"),
         ("Bateria", "Bateria de voo inteligente do T40 (BAX601), com 30.000 mAh, 52,22 V e cerca de 12 kg"),
         ("Também aceita", "A DB1560, bateria do T50, segundo o guia da bateria da DJI"),
         ("Carga da bateria", "De 9 a 12 minutos no gerador D12000iE"),
         ("Voo pairado", "18 minutos sem carga e 7 minutos pulverizando com carga total, em teste da DJI ao nível do mar"),
         ("Controle", "Controle inteligente com tela de 7,02 polegadas, o mesmo do T20P"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T40?", "É a bateria de voo inteligente do T40, modelo BAX601, com 30.000 mAh, 52,22 V e cerca de 12 kg. Segundo a DJI, no gerador D12000iE ela carrega por completo em 9 a 12 minutos. O guia da bateria da DJI também lista o T40 entre os drones compatíveis com a DB1560, a bateria do T50."),
         ("O T40 aceita o kit de quatro aspersores do T50?", "Não. A DJI informa que o T40 não suporta o kit opcional de bico centrífugo e não é compatível com o sistema de pulverização do T50. Peça de pulverização precisa ser a do modelo certo."),
         ("O T40 está voando menos tempo que antes. É a bateria?", "Pode ser. Nos testes da DJI, ao nível do mar, o T40 paira 18 minutos sem carga e 7 minutos pulverizando com carga total. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar uma nova. Se ela estiver boa, o diagnóstico olha motores e hélices."),
     ]},
    {"id": "t30", "nome": "DJI Agras T30", "curto": "T30", "rota": "/manutencao-dji-agras-t30",
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "foto": ("agras-t30", "DJI Agras T30 pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t30/specs", "bat": True,
     "lead": "Bomba, bicos, radares e bateria do T30{rev}, com atendimento em todo o Brasil. Diagnóstico primeiro, orçamento antes de qualquer serviço e teste antes de devolver o drone.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T30 para todo o Brasil: motores, radar, bomba, bicos e bateria BAX501. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores e hélices", "Ruído, vibração e folga nos rotores. Hélice trincada ou fora de balanço força o motor e o controlador."),
         ("campo", "Radar esférico e radar superior", "O radar omnidirecional e o radar de cima: erro de sensor, falha no acompanhamento de terreno ou no desvio de obstáculo."),
         ("bico", "Bomba, fluxômetro e 16 bicos", "A bomba de êmbolo, o fluxômetro e os bicos: vazão baixa, bico entupido ou gasto, vazamento e calibração."),
         ("bateria", "Bateria BAX501", "Saúde, equilíbrio das células, carcaça e conector. Bateria que perdeu capacidade encurta cada voo."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "26,4 kg sem bateria e até 73 kg na decolagem, perto do nível do mar"),
         ("Motores", "Estator de 100 × 18 mm, 77 rpm/V e 3.600 W por rotor"),
         ("Hélices", "38 polegadas de diâmetro e 20 de passo"),
         ("Tanque", "30 litros para pulverização e 40 litros para dispersão de grânulos"),
         ("Bomba", "De êmbolo, com fluxômetro eletromagnético de canal duplo e erro menor que 2%"),
         ("Bicos", "16 SX11001VS, com vazão máxima de 7,2 L/min (8 L/min com o SX110015VS opcional)"),
         ("Gota", "De 130 a 250 μm com o bico padrão"),
         ("Radar", "Radar omnidirecional esférico RD2424R, de 1,5 a 30 m, e radar superior RD2414U"),
         ("Bateria", "BAX501, com 29.000 mAh, 51,8 V e cerca de 10,1 kg"),
         ("Também aceita", "A DB1560, bateria do T50, segundo o guia da bateria da DJI"),
         ("Carga da bateria", "De 9 a 12 minutos na estação D9000i ou no carregador inteligente do T30"),
         ("Voo pairado", "20,5 minutos com 36,5 kg e 7,8 minutos com 66,5 kg de peso de decolagem"),
         ("Proteção", "IP67 no drone e IP54 na bateria"),
         ("Controle", "RM500-ENT, com tela de 5,5 polegadas, o mesmo do T10"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T30?", "É a bateria de voo inteligente BAX501, com 29.000 mAh, 51,8 V e cerca de 10,1 kg. Segundo a DJI, a estação D9000i e o carregador inteligente do T30 carregam uma bateria por completo em 9 a 12 minutos. O guia da bateria da DJI também lista o T30 entre os drones compatíveis com a DB1560, a bateria do T50."),
         ("O T30 está pulverizando menos que antes. O que pode ser?", "Bico entupido ou gasto, filtro sujo, desgaste na bomba de êmbolo ou fluxômetro descalibrado. Com os 16 bicos padrão, a DJI informa vazão máxima de 7,2 L/min. Se o seu fica bem abaixo disso, o diagnóstico mede a bomba, o fluxômetro e cada bico. Veja também o <a href=\"/drone-agricola-pulverizando-pouco\">guia de drone pulverizando pouco</a>."),
         ("Quanto tempo o T30 voa com uma bateria?", "Nos testes da DJI, com a bateria de 29.000 mAh, o T30 paira 20,5 minutos com 36,5 kg de peso de decolagem e 7,8 minutos com 66,5 kg. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar outra."),
     ]},
    {"id": "t25", "nome": "DJI Agras T25", "curto": "T25", "rota": "/manutencao-dji-agras-t25",
     "capa": ("bateria", "Bateria de drone agrícola sendo testada com multímetro"),
     "foto": None,
     "fonte": "https://ag.dji.com/pt-br/t25/specs", "bat": True,
     "lead": "Conserto, revisão e teste da bateria DB800 do T25{rev}, com atendimento em todo o Brasil. A gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T25 para todo o Brasil: motores, radar, bombas, aspersores e bateria DB800. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "4 motores e 4 hélices", "Ruído, vibração e folga. Hélice de 50 polegadas trincada ou desbalanceada sobrecarrega o motor."),
         ("campo", "Radar e visão binocular", "Radar dianteiro, radar traseiro e câmeras: erro de sensor, falha no acompanhamento de terreno ou no desvio de obstáculo."),
         ("bico", "Bombas e aspersores", "As 2 bombas de acionamento magnético e os 2 aspersores: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria DB800 e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador C8000 quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "25,4 kg sem bateria e 32 kg com bateria"),
         ("Motores", "4, com estator de 100 × 28 mm, 59 rpm/V e 4.600 W por rotor"),
         ("Hélices", "4, de 50 polegadas, em fibra de carbono com nylon"),
         ("Tanque", "20 litros para pulverização e 35 litros para dispersão de grânulos"),
         ("Bombas", "2, de acionamento magnético: até 16 L/min com 2 aspersores e 24 L/min com 4"),
         ("Aspersores", "2 LX8060SZ"),
         ("Gota", "De 50 a 500 μm"),
         ("Radar e visão", "Radar de matriz de fase dianteiro e traseiro e visão binocular de 0,5 a 29 m"),
         ("Bateria", "DB800, com 15.500 mAh, 52,22 V e cerca de 6,6 kg"),
         ("Também aceita", "A DB1560, bateria do T50, segundo o guia da bateria da DJI"),
         ("Carregador", "C8000, que carrega uma DB800 em 9 a 12 minutos"),
         ("Controle", "RM700B, com tela de 7,02 polegadas"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T25?", "É a bateria de voo inteligente DB800, com 15.500 mAh, 52,22 V e cerca de 6,6 kg. Segundo a DJI, o carregador C8000 carrega uma DB800 em 9 a 12 minutos. O guia da bateria da DJI também lista o T25 como compatível com a DB1560, a bateria de 30.000 mAh do T50."),
         ("A bateria do T25 serve no T20P?", "Serve. Segundo o guia da bateria da DJI, a DB800 é compatível com o T25, o T25P e o T20P. A bateria que vem com o T20P é outra, a BAX601 de 13.000 mAh. A DJI avisa que alguns carregadores precisam de atualização de firmware para carregar a DB800."),
         ("O T25 está com vazão baixa. O que pode ser?", "Aspersor ou filtro sujo, bomba gasta, mangueira com vazamento ou calibração errada. Segundo a DJI, as 2 bombas do T25 chegam a 16 L/min com 2 aspersores. Se o seu fica bem abaixo disso, o diagnóstico mede a vazão real e encontra a causa antes de trocar qualquer peça. Veja também o <a href=\"/drone-agricola-pulverizando-pouco\">guia de drone pulverizando pouco</a>."),
     ]},
    {"id": "t20p", "nome": "DJI Agras T20P", "curto": "T20P", "rota": "/manutencao-dji-agras-t20p",
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "foto": ("agras-t20p", "DJI Agras T20P pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t20p/specs", "bat": True,
     "lead": "Motores, radares, pulverização e bateria do T20P{rev}, com atendimento em todo o Brasil. Diagnóstico primeiro, orçamento antes de qualquer serviço e teste antes de devolver.",
     "desc": "Conserto, revisão e teste de bateria do DJI Agras T20P em todo o Brasil: motores, radares, bombas, aspersores e bateria BAX601. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "4 motores e 4 hélices", "Barulho, vibração e folga. Hélice de 54 polegadas trincada ou desbalanceada sobrecarrega o motor."),
         ("campo", "Radares e visão binocular", "Radar omnidirecional na frente e radar traseiro e inferior: erro de sensor, terreno mal acompanhado ou obstáculo não detectado."),
         ("bico", "Bombas e aspersores", "As 2 bombas de acionamento magnético e os 2 aspersores: vazão fraca, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria do T20P", "Saúde, equilíbrio das células, carcaça e conector. Bateria que perdeu capacidade encurta cada voo."),
         ("placa", "Placas, cabos e conectores", "Erro de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem danificados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "26 kg sem bateria e 32 kg com bateria"),
         ("Motores", "4, com estator de 100 × 33 mm, 48 rpm/V e 4.000 W por rotor"),
         ("Hélices", "4, de 54 polegadas"),
         ("Tanque", "20 litros para pulverização e 35 litros para dispersão de grânulos"),
         ("Bombas", "2, de acionamento magnético, até 6 L/min cada uma"),
         ("Aspersores", "2 LX8060SZ"),
         ("Gota", "De 50 a 300 μm"),
         ("Radar e visão", "Radar omnidirecional RD2484R, radar traseiro e inferior RD2484B e visão binocular"),
         ("Bateria", "Bateria de voo inteligente do T20P (BAX601), com 13.000 mAh, 52,22 V e cerca de 6 kg"),
         ("Também aceita", "A DB800, de 15.500 mAh, e a DB1560, de 30.000 mAh, segundo o guia da bateria da DJI"),
         ("Carga da bateria", "De 9 a 12 minutos no gerador D6000i ou no carregador CSX602-4500"),
         ("Voo pairado", "14,5 minutos sem carga e 7 minutos pulverizando com carga total, em teste da DJI ao nível do mar"),
         ("Controle", "RM700, com tela de 7,02 polegadas, o mesmo do T40"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T20P?", "É a bateria de voo inteligente do T20P, modelo BAX601, com 13.000 mAh, 52,22 V e cerca de 6 kg. Segundo a DJI, no gerador D6000i ou no carregador CSX602-4500 ela carrega por completo em 9 a 12 minutos."),
         ("Quais baterias servem no T20P?", "A que vem com ele é a BAX601 de 13.000 mAh, com cerca de 6 kg. Segundo o guia da bateria da DJI, o T20P também é compatível com a DB800, de 15.500 mAh, a bateria do T25, e com a DB1560, de 30.000 mAh, a bateria do T50. A DJI avisa que alguns carregadores precisam de atualização de firmware para carregar essas duas."),
         ("Quanto tempo o T20P voa com uma bateria?", "Nos testes da DJI, ao nível do mar, com vento fraco e 25 °C, o T20P paira 14,5 minutos sem carga e 7 minutos pulverizando com carga total. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar outra."),
     ]},
    {"id": "xag-p150", "nome": "XAG P150", "curto": "P150", "rota": "/manutencao-xag-p150", "marca": "XAG",
     "capa": ("diagnostico", "Diagnóstico de drone agrícola no computador da oficina"),
     "foto": None,
     "fonte": "https://www.xa.com/en/p150/p150specs", "extra": [("página do P150 no site da XAG", "https://www.xa.com/en/p150")],
     "lead": "Conserto, revisão e teste de bateria do P150{rev}, com atendimento em todo o Brasil. Drone desse porte parado pesa na safra: a gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do XAG P150 para todo o Brasil: motores, radar 4D, bombas, bicos e bateria B13970S. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores A55 e hélices", "Ruído, vibração e folga. Hélice de 1.530 mm trincada ou fora de balanço sobrecarrega o motor e o controlador."),
         ("campo", "Radar 4D e radar de terreno", "Obstáculo não detectado, altura instável sobre a lavoura ou erro de sensor no aplicativo."),
         ("bico", "Bombas e bicos centrífugos", "As 2 bombas e os 2 bicos rotativos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria B13970S e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador CM13600BH quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço de alumínio, trem de pouso e carenagem danificados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "54 kg com o sistema de pulverização e as baterias. Na pulverização, 114 kg de peso nominal de decolagem e até 125 kg"),
         ("Motores", "A55, com 55 kg de empuxo máximo e 4.700 W por motor"),
         ("Hélices", "Dobráveis, de 1.530 mm, em compósito de fibra de carbono"),
         ("Tanque", "60 litros nominais e até 70 litros, com carga máxima de 70 kg. Para grânulos, 115 litros e 70 kg"),
         ("Bombas", "2, de impulsor flexível, com até 30 L/min juntas"),
         ("Bicos", "2 bicos centrífugos rotativos, com faixa de 5 a 10 m"),
         ("Gota", "De 60 a 500 μm"),
         ("Radar", "Radar de imagem 4D RD2488, de 1,5 a 100 m, e radar de terreno de 0,5 a 100 m"),
         ("Bateria", "B13970S, com 20.000 mAh, 48,75 V e 975 Wh"),
         ("Carga da bateria", "De 30% a 95% em cerca de 11 minutos no carregador CM13600BH ou na estação GC4000+, e em cerca de 9 minutos na GC6000"),
         ("Velocidade", "Até 18 m/s. Com o desvio de obstáculo ligado, a XAG avisa que acima de 13,8 m/s a chance de falha aumenta"),
         ("Proteção", "IPX6K"),
     ],
     "faq": [
         ("Qual é a bateria do XAG P150?", "É a bateria de supercarga B13970S, com 20.000 mAh e 975 Wh. A XAG informa 1.500 ciclos para ela. No carregador CM13600BH ou na estação GC4000+, ela vai de 30% a 95% em cerca de 11 minutos."),
         ("A bateria do P100 serve no P150?", "Encaixa, mas com limite. A XAG avisa que, com a B13960S, que é a bateria do P100, do P100 Pro e do V40, ou com a B13970, o P150 não trabalha com capacidade total, e a carga não pode passar de 60 kg, nem na pulverização nem nos grânulos. Passar disso pode causar falha na bateria e acidente."),
         ("O radar do P150 não desviou de um obstáculo. O que pode ser?", "Sujeira ou dano no radar, cabo ou conector com falha, ou velocidade alta. A XAG informa que o desvio de obstáculo funciona até 13,8 m/s, que o alcance do radar depende do material, da posição e do formato do obstáculo, e pede para marcar todos os obstáculos antes da operação. No diagnóstico a gente encontra a causa. Veja também o <a href=\"/drone-agricola-com-erro-de-radar\">guia de erro de radar</a>."),
     ]},
    {"id": "xag-p100-pro", "nome": "XAG P100 Pro", "curto": "P100 Pro", "rota": "/manutencao-xag-p100-pro", "marca": "XAG",
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "foto": None,
     "fonte": "https://www.xa.com/en/p100pro/p100prospecs", "extra": [("página do P100 Pro no site da XAG", "https://www.xa.com/en/p100pro")],
     "lead": "Bombas, bicos, radar e bateria do P100 Pro{rev}, com atendimento em todo o Brasil. Diagnóstico primeiro, orçamento antes de qualquer serviço e teste antes de devolver o drone.",
     "desc": "Conserto, revisão e teste de bateria do XAG P100 Pro para todo o Brasil: motores, radar 4D, bombas, bicos e bateria B13960S. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores A50 e hélices de 55 polegadas", "Ruído, vibração e folga. Hélice trincada ou fora de balanço força o motor e o controlador."),
         ("campo", "Radar 4D e radar de terreno", "Obstáculo não detectado, altura instável sobre a lavoura ou erro de sensor no aplicativo."),
         ("bico", "Bombas peristálticas e bicos", "As 2 bombas peristálticas, as mangueiras e os 2 bicos rotativos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria B13960S e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador CM13600 quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "46 kg com bateria e sem o sistema de pulverização, com carga nominal de 50 kg"),
         ("Motores", "A50, com 52 kg de empuxo máximo e 4.100 W por motor"),
         ("Hélices", "55 polegadas de diâmetro e 15 de passo"),
         ("Tanque", "50 litros para pulverização. Para grânulos, 80 litros e 50 kg, com até 150 kg/min"),
         ("Bombas", "2 peristálticas, com até 22 L/min juntas"),
         ("Bicos", "2 bicos rotativos, com faixa de 5 a 10 m"),
         ("Gota", "De 60 a 400 μm"),
         ("Radar", "Radar de imagem 4D RD24912, de 1,5 a 80 m, e radar de terreno de 0,5 a 100 m"),
         ("Bateria", "B13960S, de polímero de lítio, com 20.000 mAh (962 Wh) e 48,1 V"),
         ("Carga da bateria", "De 30% a 95% em cerca de 11 minutos na estação GC4000+"),
         ("Carregador", "CM13600, com 3.400 W na rede de 220 a 240 V"),
         ("Proteção", "IPX6K"),
     ],
     "faq": [
         ("Qual é a bateria do XAG P100 Pro?", "É a bateria de supercarga B13960S, de polímero de lítio, com 20.000 mAh (962 Wh) e 48,1 V. Segundo a XAG, a estação GC4000+ carrega a bateria de 30% a 95% em cerca de 11 minutos."),
         ("A bateria do P100 Pro é a mesma do P100 e do V40?", "É o mesmo modelo. As fichas da XAG do P100 Pro, do P100 e do V40 listam a bateria B13960S. Antes de passar bateria de um drone para outro, vale testar cada uma: célula desequilibrada derruba o desempenho em qualquer um deles."),
         ("Qual a diferença do P100 Pro para o P100?", "Pelas fichas da XAG, o P100 Pro leva 50 kg de carga, com bombas de até 22 L/min, hélice de 55 polegadas e radar 4D de até 80 m. O P100 leva 40 litros no tanque, com bombas de até 12 L/min, hélice de 47 polegadas e radar de até 40 m. Os dois usam a bateria B13960S."),
     ]},
    {"id": "xag-p100", "nome": "XAG P100", "curto": "P100", "rota": "/manutencao-xag-p100", "marca": "XAG",
     "capa": ("bicos", "Bicos de um drone agrícola pulverizando sobre a lavoura"),
     "foto": ("xag-p100", "XAG P100 exposto numa feira agrícola"),
     "fonte": "https://www.xa.com/en/p100/p100specs",
     "lead": "Conserto, revisão e teste de bateria do P100{rev}, com atendimento em todo o Brasil. A gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do XAG P100 para todo o Brasil: motores, radar, bombas, bicos e bateria B13960S. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores A45 e hélices de 47 polegadas", "Ruído, vibração e folga. Hélice trincada ou fora de balanço força o motor e o controlador."),
         ("campo", "Radar dinâmico e radar de terreno", "Obstáculo não detectado, altura instável sobre a lavoura ou erro de sensor no aplicativo."),
         ("bico", "Bombas peristálticas e bicos", "As 2 bombas peristálticas, as mangueiras e os 2 bicos centrífugos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria B13960S e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador CM12500P quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "48 kg com o sistema de pulverização e as baterias, e 88 kg de peso nominal de decolagem pulverizando"),
         ("Motores", "A45, com estator de 136 × 27 mm, 78 rpm/V, 45 kg de empuxo máximo e 4.000 W por motor"),
         ("Hélices", "P4718, com 47 polegadas de diâmetro e 18 de passo"),
         ("Tanque", "40 litros para pulverização. Para grânulos, 60 litros e 40 kg"),
         ("Bombas", "2 peristálticas, com até 12 L/min juntas"),
         ("Bicos", "2 bicos centrífugos, com faixa de 5 a 10 m"),
         ("Gota", "De 60 a 400 μm"),
         ("Radar", "Radar dinâmico RD24412, de 1,5 a 40 m, e radar de terreno de 0,5 a 100 m"),
         ("Bateria", "B13960S, de polímero de lítio, com 20.000 mAh (962 Wh) e 48,1 V"),
         ("Carregador", "CM12500P, de 2,5 kW, ou a estação GC4000+"),
         ("Voo pairado", "16 minutos sem carga, com 48 kg, e 6 minutos com carga total, com 88 kg, perto do nível do mar"),
         ("Proteção", "IPX7"),
     ],
     "faq": [
         ("Qual é a bateria do XAG P100?", "É a bateria de supercarga B13960S, de polímero de lítio, com 20.000 mAh (962 Wh) e 48,1 V. A ficha da XAG lista o carregador CM12500P, de 2,5 kW, e a estação GC4000+. A mesma B13960S aparece nas fichas do P100 Pro e do V40."),
         ("Quanto tempo o P100 voa?", "Nos testes da XAG, perto do nível do mar e com vento abaixo de 3 m/s, o P100 paira 16 minutos sem carga, com 48 kg, e 6 minutos com carga total, com 88 kg de peso de decolagem. Se o seu fica bem abaixo disso em condições parecidas, vale testar as baterias antes de comprar outras."),
         ("O P100 está pulverizando menos que antes. O que pode ser?", "Mangueira da bomba peristáltica gasta, filtro ou bico entupido, ou vazamento. A XAG informa vazão máxima de 12 L/min com as 2 bombas. Se o seu fica bem abaixo disso, o diagnóstico mede as bombas e os bicos. Veja também o <a href=\"/drone-agricola-pulverizando-pouco\">guia de drone pulverizando pouco</a>."),
     ]},
    {"id": "xag-p60", "nome": "XAG P60", "curto": "P60", "rota": "/manutencao-xag-p60", "marca": "XAG",
     "capa": ("bateria", "Bateria de drone agrícola sendo testada com multímetro"),
     "foto": None,
     "fonte": "https://www.xa.com/en/p60/p60specs", "extra": [("página do P60 no site da XAG", "https://www.xa.com/en/p60")],
     "lead": "Conserto, revisão e teste de bateria do P60{rev}, com atendimento em todo o Brasil. A gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do XAG P60 para todo o Brasil: motores, radar 4D, bombas, bicos e bateria B13970S. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Motores A30 e hélices", "Ruído, vibração e folga. Hélice trincada ou fora de balanço força o motor e o controlador."),
         ("campo", "Radar 4D e radar de terreno", "Obstáculo não detectado, altura instável sobre a lavoura ou erro de sensor no aplicativo."),
         ("bico", "Bombas e bicos rotativos", "As 2 bombas e os 2 bicos rotativos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria B13970S e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador CM13600BH quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço de alumínio, trem de pouso e carenagem danificados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "37,5 kg com o sistema de pulverização e as baterias, e 67,5 kg de peso nominal de decolagem pulverizando"),
         ("Motores", "A30, com 30 kg de empuxo máximo e 2.200 W por motor"),
         ("Hélices", "1.232 mm, em compósito de fibra de carbono"),
         ("Tanque", "30 litros e 30 kg para pulverização. Para grânulos, 45 litros e 25 kg, com até 190 kg/min"),
         ("Bombas", "2, com até 30 L/min juntas"),
         ("Bicos", "2 bicos rotativos"),
         ("Gota", "De 60 a 500 μm"),
         ("Radar", "Radar de imagem 4D RD2488, de 1,5 a 100 m, e radar de terreno de 0,5 a 100 m"),
         ("Bateria", "B13970S, com 20.000 mAh, 48,75 V e 975 Wh"),
         ("Carga da bateria", "De 30% a 95% em cerca de 11 minutos no carregador CM13600BH ou na estação GC4000+"),
         ("Velocidade", "Até 13,8 m/s"),
         ("Proteção", "IPX6K"),
     ],
     "faq": [
         ("Qual é a bateria do XAG P60?", "É a mesma do P150: a bateria de supercarga B13970S, com 20.000 mAh e 975 Wh. A XAG informa 1.500 ciclos para ela. No carregador CM13600BH ou na estação GC4000+, ela vai de 30% a 95% em cerca de 11 minutos."),
         ("A bateria do P100 serve no P60?", "A XAG avisa que, com a B13960S, que é a bateria do P100, do P100 Pro e do V40, ou com a B13970, o P60 não trabalha com capacidade total. Para usar o drone com a carga cheia, a bateria indicada é a B13970S."),
         ("Qual a diferença do P60 para o P150?", "Pelas fichas da XAG, o P60 leva 30 kg no tanque de pulverização e o P150 leva até 70 kg. Os dois usam a bateria B13970S, 2 bombas de até 30 L/min juntas e o radar 4D RD2488, de 1,5 a 100 m."),
     ]},
    {"id": "xag-v40", "nome": "XAG V40", "curto": "V40", "rota": "/manutencao-xag-v40", "marca": "XAG",
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "foto": None,
     "fonte": "https://www.xa.com/en/v40/v40specs", "extra": [("página do V40 no site da XAG", "https://www.xa.com/en/v40")],
     "lead": "Conserto, revisão e teste de bateria do V40{rev}, com atendimento em todo o Brasil. A gente encontra o defeito, passa o orçamento antes de mexer e devolve o drone testado.",
     "desc": "Conserto, revisão e teste de bateria do XAG V40 para todo o Brasil: rotores, radar, bombas, bicos e bateria B13960S. Orçamento antes do serviço.",
     "revisa": [
         ("motor", "Os 2 rotores basculantes", "O V40 voa com 2 rotores que inclinam: motor, hélice e o mecanismo de inclinação precisam estar sem folga e sem vibração."),
         ("campo", "Radar dinâmico e radar de terreno", "Obstáculo não detectado, altura instável sobre a lavoura ou erro de sensor no aplicativo."),
         ("bico", "Bombas peristálticas e bicos", "As 2 bombas peristálticas, as mangueiras e os 2 bicos centrífugos: vazão baixa, gota irregular, vazamento e calibração."),
         ("bateria", "Bateria B13960S e carregador", "Saúde, equilíbrio das células, carcaça e conector da bateria, e o carregador CM12500P quando ele vem junto."),
         ("placa", "Placas, cabos e conectores", "Falha de comunicação depois de chuva, poeira, calda ou queda."),
         ("helice", "Braços e estrutura", "Braço, trem de pouso e carenagem trincados ou quebrados em queda ou no transporte."),
     ],
     "ficha": [
         ("Peso", "29,8 kg com bateria e tanque vazio, 45,8 kg de peso nominal de decolagem e até 48 kg"),
         ("Rotores", "2, basculantes, com motores A45 de 45 kg de empuxo máximo e 4.000 W cada"),
         ("Hélices", "P4718, com 47 polegadas de diâmetro e 18 de passo"),
         ("Tanque", "16 litros para pulverização e 25 litros para dispersão de grânulos"),
         ("Bombas", "2 peristálticas, com até 10 L/min juntas"),
         ("Bicos", "2 bicos centrífugos, com faixa de 5 a 10 m"),
         ("Gota", "De 60 a 400 μm"),
         ("Radar", "Radar dinâmico RD2436, de 1,5 a 40 m, e radar de terreno de 0,5 a 100 m"),
         ("Bateria", "B13960S, de polímero de lítio, com 20 Ah (962 Wh)"),
         ("Carregador", "CM12500P, de 2,5 kW, ou a estação GC4000+"),
         ("Voo pairado", "12 minutos sem carga, com 29,8 kg, e 6,8 minutos com carga total, com 45,8 kg, perto do nível do mar"),
         ("Velocidade", "Até 8 m/s em operação"),
         ("Proteção", "IP67"),
     ],
     "faq": [
         ("Qual é a bateria do XAG V40?", "É a bateria de supercarga B13960S, de polímero de lítio, com 20 Ah (962 Wh). É o mesmo modelo que as fichas da XAG listam para o P100 e o P100 Pro."),
         ("Quanto tempo o V40 voa com uma bateria?", "Nos testes da XAG, perto do nível do mar e com vento abaixo de 3 m/s, o V40 paira 12 minutos sem carga e 6,8 minutos com carga total, com 45,8 kg de peso de decolagem. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar outra."),
         ("O V40 está vibrando ou fazendo barulho. O que pode ser?", "Hélice trincada ou fora de balanço, folga no motor ou no mecanismo que inclina o rotor, ou parafuso solto. Com só 2 rotores, cada um sustenta metade do drone, então vale parar e conferir logo. Veja também o <a href=\"/motor-de-drone-agricola-com-barulho\">guia de motor com barulho</a>."),
     ]}
]
PDF_BATERIA = "https://dl.djicdn.com/downloads/t50_t25/20250109/DB1560_DB800_Intelligent_Flight_Battery_User_Guide_v1.0_16lans.pdf"
PDF_MANUAL = "https://dl.djicdn.com/downloads/t50_t25/20250109/T50_T25_User_Manual_v1.0_PT-BR.pdf"
def fontes_modelo(m):
    marca = m.get("marca", "DJI")
    fontes = [(f'ficha técnica do {m["nome"]} no site da {marca}', m["fonte"]), *m.get("extra", [])]
    if m.get("bat"):
        fontes.append(("guia da bateria DB1560 e DB800", PDF_BATERIA))
    return fontes


FICHAS = {m["rota"]: (m["nome"], " e ".join(u for _, u in fontes_modelo(m)), m["ficha"]) for m in MODPAG}


def mods_html():
    return '<nav class="mods" aria-label="Páginas por modelo">' + "".join(f'<a class="mod" href="{m["rota"]}"><span>{m["nome"]}</span>{SETA}</a>' for m in MODPAG) + "</nav>"


def pag_modelo(m):
    c, nome = m["curto"], m["nome"]
    ctx = "modelo-" + m["id"]
    corpo = cabeca("Manutenção do", nome, m["lead"].format(rev=", " + REVENDA if REVENDA else ""), ctx, nome, m["capa"][0], m["capa"][1],
                   meio=("Drones", "/manutencao-de-drones-agricolas"))
    corpo += f'''<section class="secao"><div class="wrap">{tit("O que a gente revisa", "no " + c)}{lista_blocos(m["revisa"])}</div></section>'''
    linhas = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in m["ficha"])
    foto_ = ""
    if m["foto"]:
        foto_ = f'<div class="ficha__foto"><img src="/assets/img/drones/{m["foto"][0]}.webp" width="720" height="540" alt="{m["foto"][1]}" loading="lazy" decoding="async"></div>'
    links = [f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in fontes_modelo(m)]
    fonte = f"Fontes: {junta(links)}, consultados em dezembro de 2026." if len(links) > 1 else f"Fonte: {links[0]}, consultada em dezembro de 2026."
    corpo += f'''<section class="secao secao--branca"><div class="wrap">{tit("Ficha técnica", "do " + c)}
<p class="sub sub--centro">Os números oficiais da {m.get("marca", "DJI")} que mais aparecem no conserto e no teste de bateria.</p>
<div class="ficha{"" if foto_ else " ficha--so"}">{foto_}<div><dl>{linhas}</dl>
<p class="ficha__fonte">{fonte}</p></div></div></div></section>'''
    faq = [faq_revenda(m), *m["faq"], *(P[q] for q in ("O orçamento sai", "Quanto tempo"))]
    corpo += revisao() + perguntas_html(faq) + chamada(f"Seu {c}", "está parado?", "Mande o que está acontecendo. Uma foto do erro no aplicativo ou um vídeo já ajudam no diagnóstico.", ctx + "-final")
    lds = (ld(servico_ld(f"Manutenção do {nome}", m["rota"], m["desc"])) + ld(faq_ld(faq))
           + ld(migalhas_ld([("Início", "/"), ("Manutenção de drones agrícolas", "/manutencao-de-drones-agricolas"), (nome, m["rota"])])))
    return pagina(f"Manutenção e conserto do {nome} | Rotor Agro", m["desc"], corpo, m["rota"], lds)


# ------------------------------------------------------------------ guias por problema
# O que vem marcado como "a DJI orienta" sai do manual do usuário do T50/T25 (PT-BR, v1.0), do guia da bateria DB1560/DB800,
# das perguntas frequentes do T50 e da ficha do T100, lidos em 04/12/2026. O resto é orientação de oficina, sem atribuir à DJI.
F_MANUAL = ("manual do usuário do T50 e do T25", PDF_MANUAL)
F_BATERIA = ("guia da bateria DB1560 e DB800", PDF_BATERIA)
F_FAQ50 = ("perguntas frequentes do T50", "https://ag.dji.com/pt-br/t50/faq")
F_T100 = ("ficha técnica do T100", "https://ag.dji.com/pt-br/t100/specs")
GUIA_PUBLICADO = "2026-12-04"

GUIAS = [
    {"id": "bateria-estufada", "rota": "/bateria-de-drone-estufada", "curto": "Bateria estufada", "icone": "bateria",
     "titulo": "Bateria de drone estufada: o que fazer",
     "h1": ("Bateria de drone", "estufada"),
     "capa": ("bateria", "Bateria de drone agrícola sendo testada com multímetro"),
     "card": ("Bateria estufada", "Carcaça inchada, vazando ou deformada. O que fazer agora e como evitar nas outras."),
     "desc": "Bateria de drone agrícola estufada sai de uso na hora. Veja o que fazer agora, o que a DJI orienta e como guardar as outras baterias com segurança.",
     "lead": "Pare de usar e não carregue. Desligue, tire do drone e do carregador e deixe a bateria numa área aberta, longe de pessoas e de material que pega fogo. Não fure nem desmonte.",
     "zap": "estou com uma bateria de drone estufada.",
     "tit_passos": ("O que fazer", "agora"),
     "passos": [
         ("Pare de usar e não carregue", "Bateria inchada, vazando ou danificada não volta para o drone nem para o carregador, nem para terminar a aplicação do dia."),
         ("Desligue e desconecte", "Tire a bateria do drone, do carregador e do gerador. Sempre levante pela alça, sem apertar a carcaça."),
         ("Deixe numa área aberta", "Longe de pessoas, do galpão e de material que pega fogo, como palha, madeira, combustível e defensivo."),
         ("Não fure nem desmonte", "Furar ou abrir a bateria pode causar vazamento, fogo ou explosão. O líquido de dentro é corrosivo."),
         ("Teste as outras do lote", "Se uma estufou, vale conferir as que foram carregadas e guardadas do mesmo jeito antes da próxima aplicação."),
     ],
     "tit_causas": ("Por que a bateria", "estufa"),
     "causas": [
         ("prazo", "Calor", "Bateria no sol, dentro do carro ou carregada ainda quente, logo depois do voo."),
         ("bateria", "Descarga profunda", "Voar até a bateria acabar ou guardar a bateria vazia por meses danifica as células."),
         ("helice", "Queda ou pancada", "Uma batida pode danificar as células por dentro, mesmo sem marca na carcaça."),
         ("bico", "Água e calda", "Líquido e umidade corroem as células e os conectores."),
         ("placa", "Carregador errado", "Carregador com defeito ou que não é o indicado para aquela bateria."),
         ("diagnostico", "Fim da vida útil", "Com os ciclos, as células se desgastam e a bateria fica mais sensível a calor e carga."),
     ],
     "dji": [
         ("Bateria inchada", "Não use bateria inchada, vazando ou danificada."),
         ("Bateria que caiu", "Não use bateria que caiu. Depois de um acidente, a bateria deve ser trocada."),
         ("Calor", "Não use nem carregue perto de fonte de calor e não deixe a bateria dentro do carro em dia quente."),
         ("Depois do voo", "A bateria sai quente do voo. Carregue no dissipador de calor refrigerado a ar, senão o carregamento pode ser bloqueado."),
         ("Carga mínima", "Não voe com a bateria abaixo de 15%."),
         ("Fogo", "Incêndio de bateria se apaga com água, areia ou extintor de pó seco."),
         ("Descarte", "Bateria que não pode ser descarregada por completo não vai para caixa de reciclagem comum: procure uma empresa de reciclagem de baterias."),
         ("Garantia", "A DB1560 e a DB800 têm garantia de 1.500 ciclos ou 12 meses, o que vier primeiro. Se a bateria ficar 5 meses ou mais sem carregar nem descarregar, perde a garantia."),
     ],
     "fontes": [F_BATERIA, F_MANUAL],
     "faq": [
         ("Bateria estufada tem conserto?", "Não vale o risco. A DJI orienta não usar bateria inchada, vazando ou danificada. Ela sai de uso e vai para o descarte correto. O que vale fazer é testar as outras baterias, para saber se o problema ficou só nessa."),
         ("Dá para usar a bateria estufada até o fim da safra?", "Não. Bateria estufada pode pegar fogo carregando ou em voo, e um incêndio no galpão ou na lavoura custa muito mais que uma bateria nova."),
         ("Como evitar que a bateria do drone estufe?", "Deixe a bateria esfriar antes de carregar, ou use o dissipador de calor refrigerado a ar. Não voe abaixo de 15% de carga, não deixe a bateria no sol nem dentro do carro e, na entressafra, não guarde a bateria vazia."),
         ("Como guardar a bateria do drone na entressafra?", "Em lugar seco, entre -20 e 40 °C, fora do drone e sem deixar a bateria totalmente vazia. Para mais de 3 meses parada, a DJI recomenda um saco de segurança para bateria e uma carga e descarga completa pelo menos a cada 3 meses."),
         ("Onde descartar bateria de drone estufada?", "Em empresa de reciclagem de baterias ou ponto de coleta que aceite bateria de lítio, nunca no lixo comum. Se tiver dúvida, chame a gente no WhatsApp que a gente orienta o caminho."),
     ],
     "chamada": ("Bateria estufada", "ou fraca?", "Mande a foto da bateria e do rótulo. A gente avalia e testa as outras do lote.")},

    {"id": "erro-de-radar", "rota": "/drone-agricola-com-erro-de-radar", "curto": "Erro de radar", "icone": "campo",
     "titulo": "Drone agrícola com erro de radar: causas e o que fazer",
     "h1": ("Drone agrícola com", "erro de radar"),
     "capa": ("diagnostico", "Diagnóstico de drone agrícola no computador da oficina"),
     "card": ("Erro de radar", "Sem acompanhamento de terreno nem desvio de obstáculo. O que conferir no campo."),
     "desc": "Drone agrícola com erro de radar ou de visão: o que conferir no campo, o que a DJI orienta para limpar o radar e quando o problema é caso de oficina.",
     "lead": "Fotografe o erro, desligue o drone e limpe a tampa do radar e as câmeras com pano úmido e macio. Se o erro voltar com tudo limpo e sem trinca, o problema está no módulo, no cabo ou no conector.",
     "zap": "meu drone está com erro de radar.",
     "tit_passos": ("O que conferir", "no campo"),
     "passos": [
         ("Fotografe o erro", "Tire foto da mensagem no aplicativo antes de reiniciar. Ela economiza tempo no diagnóstico."),
         ("Desligue e limpe", "Com o drone desligado, limpe a tampa do radar com pano úmido e macio e deixe secar ao ar. Nas câmeras de visão, tire primeiro a areia maior e depois passe pano limpo e macio."),
         ("Confira a tampa", "Trinca, lasca, amassado ou deformação na tampa do radar já é motivo para não voar no automático."),
         ("Olhe o lugar do voo", "Luz fraca, terreno sem textura, vários drones perto um do outro e área com fio de energia atrapalham o radar e as câmeras."),
         ("Voltou o erro? Não insista", "Com tudo limpo e inteiro, o erro que continua pede diagnóstico. Voar sem radar no automático é arriscar o drone."),
     ],
     "tit_causas": ("O que causa", "erro de radar"),
     "causas": [
         ("campo", "Sujeira e calda", "Poeira, barro e resto de calda na tampa do radar ou nas lentes das câmeras."),
         ("helice", "Pancada ou queda", "Tampa trincada, módulo desalinhado ou suporte do radar torto depois de uma batida."),
         ("placa", "Cabo e conector", "Mau contato no cabo ou no conector do radar, que aparece depois de chuva, lavagem ou muita vibração."),
         ("drone", "Condição do voo", "Luz fraca, terreno liso, outros drones perto e fio de energia na área."),
         ("diagnostico", "Firmware", "Drone ou controle com versão desatualizada, que vale conferir antes de trocar peça."),
         ("motor", "Módulo com defeito", "Quando nada disso resolve, o próprio módulo do radar pode ter falhado."),
     ],
     "dji": [
         ("Cuidado", "O radar é um instrumento de precisão. Não aperte, não toque e não bata no módulo."),
         ("Antes de voar", "Confira se o radar está limpo e se a tampa não está rachada, lascada, afundada ou deformada."),
         ("Limpeza do radar", "Limpe a tampa com pano úmido e macio e deixe secar ao ar antes de voar de novo."),
         ("Câmeras", "Com o drone desligado, tire primeiro cascalho e areia maiores e depois limpe a lente com pano limpo e macio."),
         ("Quando funciona", "O desvio de obstáculo e o acompanhamento de terreno funcionam em rota AB e em operação automática, não em rota manual, e pedem luz moderada, terreno com textura e câmeras sem mancha."),
         ("Vários drones", "A sensibilidade do radar pode cair quando vários drones voam perto um do outro."),
         ("Fios", "O desvio de obstáculo não é recomendado perto de fio de energia ou cabo de sustentação. No T100, fios e estais devem ser marcados como obstáculo no aplicativo."),
     ],
     "fontes": [F_MANUAL, F_FAQ50, F_T100],
     "faq": [
         ("Dá para voar com o radar dando erro?", "Não é recomendado. Sem radar, o drone perde o acompanhamento de terreno e o desvio de obstáculo, e a DJI pede que o radar esteja limpo e inteiro antes de cada voo."),
         ("O drone desviou de tudo, mas bateu num fio. É defeito do radar?", "Nem sempre. A DJI informa que o desvio de obstáculo não é recomendado perto de fio de energia e cabo de sustentação, e na ficha do T100 pede que fios e estais sejam marcados como obstáculo no aplicativo. Depois da batida, vale revisar o drone inteiro."),
         ("Quanto custa consertar o radar do drone?", "Depende da causa. Limpeza, conector, cabo, tampa e módulo inteiro têm custos bem diferentes. Por isso o diagnóstico vem primeiro, com o orçamento antes de qualquer serviço."),
         P["Quanto tempo"],
     ],
     "chamada": ("Erro de radar", "que não sai?", "Mande a foto do erro no aplicativo e o modelo do drone.")},

    {"id": "pulverizando-pouco", "rota": "/drone-agricola-pulverizando-pouco", "curto": "Drone pulverizando pouco", "icone": "bico",
     "titulo": "Drone agrícola pulverizando pouco: vazão baixa e bico entupido",
     "h1": ("Drone pulverizando", "pouco ou falhando"),
     "capa": ("bicos", "Bicos de um drone agrícola pulverizando sobre a lavoura"),
     "card": ("Pulverizando pouco", "Vazão baixa, faixa falhando ou área que não fecha com a calda."),
     "desc": "Drone agrícola com vazão baixa, bico entupido ou faixa falhando: o que conferir no campo, como recalibrar a vazão e quando a bomba precisa de oficina.",
     "lead": "Comece pelo simples: limpe o filtro do tanque, os aspersores e as mangueiras e procure vazamento. Depois recalibre o medidor de vazão no aplicativo. Se a vazão continuar baixa, é hora de testar a bomba.",
     "zap": "meu drone está pulverizando pouco.",
     "tit_passos": ("O que conferir", "no campo"),
     "passos": [
         ("Passe água limpa", "Encha o tanque com água limpa e pulverize até esvaziar. No fim do dia de aplicação, a DJI manda repetir mais duas vezes."),
         ("Limpe filtro e aspersores", "Tire o filtro e os aspersores, limpe as obstruções e deixe de molho em água limpa."),
         ("Confira mangueiras e conexões", "Vazamento, dobra ou conector frouxo deixam entrar ar e derrubam a vazão."),
         ("Recalibre o medidor de vazão", "Pelo aplicativo, com cerca de 2 litros de água no tanque. Recalibre sempre que trocar para uma calda mais grossa ou mais fina."),
         ("Continua baixa? Diagnóstico", "Bomba, disco do aspersor e medidor de vazão se gastam com as horas de uso e precisam de teste na bancada."),
     ],
     "tit_causas": ("O que derruba", "a vazão"),
     "causas": [
         ("bico", "Filtro e aspersor entupidos", "Resto de calda seca, pó molhável e sujeira da água fecham o filtro e o aspersor."),
         ("diagnostico", "Medidor de vazão descalibrado", "O aplicativo calcula a dose errada e a área não fecha com o volume de calda."),
         ("motor", "Bomba gasta", "Com as horas de uso, a bomba perde força e não entrega a vazão de antes."),
         ("placa", "Mangueira e conexão", "Vazamento, dobra ou conector frouxo no caminho da calda."),
         ("revisao", "Disco do aspersor gasto", "Com o disco centrífugo gasto, a gota sai irregular e a faixa falha."),
         ("campo", "Calda diferente", "Produto mais grosso ou mistura nova muda a vazão real até o medidor ser recalibrado."),
     ],
     "dji": [
         ("Fim do dia", "Encha o tanque com água limpa ou com água e sabão e pulverize até esvaziar. Repita mais duas vezes."),
         ("Aspersores", "Tire o protetor e os aspersores do tanque, limpe as obstruções e deixe de molho em água limpa por 12 horas."),
         ("Quando limpar", "Só depois que o drone voltar à temperatura normal, nunca logo depois da aplicação."),
         ("A cada 100 voos ou 20 horas", "Confira a atomização dos aspersores, limpe bem os discos centrífugos e troque o filtro do tanque. Com pulverização muito fraca, troque os discos."),
         ("Todo dia", "Mangueiras e conectores das mangueiras são conferidos antes de começar a operação."),
         ("Recalibrar a vazão", "Ao trocar para um líquido de viscosidade diferente ou quando o erro entre a área real e a teórica passar de 15%."),
         ("Vida útil", "Troca recomendada do aspersor e da mangueira depois de 1.000 horas de uso."),
     ],
     "fontes": [F_MANUAL],
     "faq": [
         ("Como calibrar a vazão do drone DJI?", "No T50 e no T25, a DJI orienta colocar cerca de 2 litros de água no tanque, abrir a calibração do sistema de pulverização no aplicativo e calibrar o medidor de vazão. O resultado aparece no aplicativo. Se a calibração falhar, a notificação mostra o motivo."),
         ("Por que a área aplicada não bate com o volume de calda?", "Uma das causas é o medidor de vazão fora de calibração, principalmente depois de trocar de produto. A DJI manda recalibrar quando o erro entre a área real e a teórica passa de 15%. Se continuar depois da calibração, vale testar a bomba e os aspersores."),
         ("Precisa trocar a bomba?", "Só depois do teste. Filtro sujo, aspersor entupido e mangueira com vazamento derrubam a vazão do mesmo jeito que uma bomba gasta, e custam bem menos para resolver."),
         ("Vocês calibram a pulverização?", "Sim. Bicos, bomba, mangueiras e medidor de vazão são conferidos e calibrados para a calda cair na dose certa."),
     ],
     "chamada": ("Vazão baixa", "que não resolve?", "Mande o modelo do drone e o que já foi conferido.")},

    {"id": "drone-caiu", "rota": "/drone-agricola-caiu", "curto": "Drone que caiu", "icone": "helice",
     "titulo": "Drone agrícola caiu: o que fazer depois da queda",
     "h1": ("Drone agrícola caiu:", "o que fazer agora"),
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "card": ("Drone que caiu", "Os primeiros minutos depois da queda, o que guardar e o que a oficina confere."),
     "desc": "Drone agrícola caiu? Veja o que fazer nos primeiros minutos, o que a DJI orienta sobre a bateria e o aviso da queda e o que a oficina confere antes de voar.",
     "lead": "Espere as hélices pararem, desligue e tire a bateria, e afaste a bateria de pessoas e de material que pega fogo. Não religue para testar. Fotografe tudo e não apague o registro do voo.",
     "zap": "meu drone caiu e preciso de uma avaliação.",
     "tit_passos": ("O que fazer", "depois da queda"),
     "passos": [
         ("Segurança primeiro", "Espere as hélices pararem antes de chegar perto. Desligue o drone e tire a bateria."),
         ("Separe a bateria", "A DJI orienta não usar bateria que caiu. Deixe em área aberta, longe de pessoas e de material que pega fogo, e observe se esquenta, solta fumaça ou estufa."),
         ("Não religue para testar", "Ligar e decolar para ver se está tudo bem pode transformar um braço trincado em perda total."),
         ("Fotografe e guarde as peças", "Fotos do drone, do local e das peças soltas. Guarde tudo que quebrou."),
         ("Salve o registro do voo", "Não apague nada do aplicativo. A DJI pede que a queda descontrolada seja informada em até 2 dias úteis, com os dados do voo."),
         ("Revisão completa antes de voar", "Todas as partes do drone precisam ser inspecionadas e reparadas antes do próximo voo."),
     ],
     "tit_causas": ("O que a oficina", "confere"),
     "causas": [
         ("helice", "Hélices e braços", "Hélice trincada, braço torto e conector do braço com folga."),
         ("motor", "Motores e bases", "Eixo empenado, rolamento batido e base do motor danificada."),
         ("campo", "Radar e câmeras", "Tampa e suporte do radar e lentes das câmeras de visão."),
         ("placa", "Placas e conectores", "Controladores, cabos e conectores que soltaram ou trincaram no impacto."),
         ("bico", "Tanque e pulverização", "Tanque, mangueiras, bomba e aspersores, principalmente se o drone caiu carregado."),
         ("bateria", "Bateria", "A bateria que estava no drone na queda sai de uso, como orienta a DJI."),
     ],
     "dji": [
         ("Depois de acidente", "Inspecione todas as partes do drone e faça os reparos e trocas necessários antes do próximo voo."),
         ("Bateria", "Depois de um acidente, a bateria não deve ser usada de novo. Não use bateria que caiu."),
         ("Bateria na água", "Se a bateria cair na água com o drone em voo, tire na hora, deixe em área aberta e segura e não use de novo."),
         ("Aviso da queda", "Queda descontrolada ou drone que voou para longe deve ser informado à DJI em até 2 dias úteis, com o envio dos dados do voo."),
         ("Motor", "O motor e a base do motor devem ser inspecionados sempre que sofrerem pancada."),
         ("Registro do voo", "No T100, a DJI informa que a responsabilidade por uma colisão pode ser definida pela análise dos registros do voo."),
     ],
     "fontes": [F_MANUAL, F_BATERIA, F_T100],
     "faq": [
         ("Drone agrícola que caiu tem conserto?", "Muitas vezes, sim. Depende do que quebrou: hélice e braço são trocas simples, placa e motor pesam mais no orçamento. O diagnóstico mostra o que foi atingido e quanto custa antes de você decidir."),
         ("A bateria que estava no drone pode ser usada de novo?", "Não. A DJI orienta não usar bateria que caiu e trocar a bateria depois de um acidente. Mesmo sem marca por fora, as células podem ter sido danificadas."),
         ("Preciso avisar a DJI sobre a queda?", "Segundo o manual do T50 e do T25, sim: queda descontrolada deve ser informada à DJI em até 2 dias úteis, com o envio dos dados do voo. Por isso o registro do voo não pode ser apagado."),
         P["O orçamento sai"],
     ],
     "chamada": ("O drone", "caiu?", "Mande as fotos do drone e do local. O orçamento sai antes do conserto.")},

    {"id": "motor-barulho", "rota": "/motor-de-drone-agricola-com-barulho", "curto": "Motor com barulho", "icone": "motor",
     "titulo": "Motor de drone agrícola com barulho ou vibração",
     "h1": ("Motor de drone com", "barulho ou vibração"),
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "card": ("Motor com barulho", "Vibração no voo, motor áspero ou esquentando mais que os outros."),
     "desc": "Motor de drone agrícola com barulho, vibração ou esquentando: o que conferir nas hélices e nos motores e de quanto em quanto tempo a DJI manda trocar.",
     "lead": "Pouse, tire a bateria e confira as hélices: trinca, lasca, folga e calda seca desbalanceiam o rotor. Depois gire cada motor com a mão. Se algum estiver áspero ou com folga, é caso de oficina.",
     "zap": "o motor do meu drone está com barulho ou vibração.",
     "tit_passos": ("O que conferir", "antes de voar"),
     "passos": [
         ("Pouse e tire a bateria", "Não continue a aplicação com vibração. Sem a bateria, o drone fica seguro para inspecionar."),
         ("Confira as hélices", "Trinca, lasca, ponta gasta, hélice solta ou resto de calda seca."),
         ("Gire os motores com a mão", "Motor bom gira liso. Áspero, com estalo ou com folga no eixo indica rolamento ou eixo com problema."),
         ("Limpe motor e hélice", "Poeira e calda nos motores, hélices e dissipadores saem com pano úmido e depois pano seco."),
         ("Guarde o vídeo do barulho", "Se tiver um vídeo do voo com o som, mande junto. Ele ajuda muito no diagnóstico."),
     ],
     "tit_causas": ("O que causa", "barulho e vibração"),
     "causas": [
         ("helice", "Hélice danificada", "Trinca, lasca, ponta gasta ou calda seca tiram a hélice de balanço."),
         ("motor", "Rolamento gasto", "O motor fica áspero, faz ruído metálico e esquenta mais que os outros."),
         ("drone", "Eixo empenado", "Depois de uma batida, o eixo pode entortar e o rotor gira torto."),
         ("revisao", "Folga na fixação", "Adaptador da hélice, parafusos do braço ou base do motor com folga."),
         ("placa", "Controlador do motor", "Controlador travando ou esquentando demais causa falha e corte no motor."),
         ("prazo", "Horas de uso", "Motor, hélice e base do motor têm vida útil em horas e passam do ponto sem avisar."),
     ],
     "dji": [
         ("Hélices", "Troque hélice gasta e confira se há hélice solta a cada 100 voos ou 20 horas de voo."),
         ("Inspeção do motor", "Primeira inspeção depois de 100 voos e, depois, a cada 100 horas. Também quando o controlador travar, a temperatura do motor ou do controlador ficar anormal ou o motor sofrer pancada."),
         ("Vida útil", "Troca recomendada do motor depois de 1.000 horas de uso, da hélice depois de 700 e da base do motor depois de 500."),
         ("Controlador do motor", "Inspeção a cada 6 meses e troca recomendada depois de 36 meses de uso."),
         ("Fixação", "Adaptador da hélice conferido antes de cada dia de operação e parafusos dos braços todo mês."),
         ("Limpeza", "Poeira e calda nos motores, hélices e dissipadores saem com pano úmido e, depois, pano seco."),
     ],
     "fontes": [F_MANUAL],
     "faq": [
         ("Dá para continuar voando com o motor fazendo barulho?", "Não é uma boa ideia. Vibração acelera o desgaste do motor, do controlador e dos braços, e um motor que para em voo derruba o drone carregado de calda."),
         ("De quanto em quanto tempo trocar a hélice do drone agrícola?", "No T50 e no T25, a DJI recomenda trocar a hélice depois de 700 horas de uso e conferir desgaste e folga a cada 100 voos ou 20 horas. Hélice trincada ou lascada sai na hora, seja qual for o tempo de uso."),
         ("Quando trocar o motor do drone agrícola?", "No T50 e no T25, a DJI recomenda trocar o motor depois de 1.000 horas de uso e inspecionar a cada 100 horas. Motor com rolamento gasto ou eixo empenado pode precisar de troca antes disso."),
         P["Quanto custa"],
     ],
     "chamada": ("Motor fazendo", "barulho?", "Mande um vídeo com o som e o modelo do drone.")},
]
GUIA_ROTAS = {g["rota"] for g in GUIAS}


def guias_pills(excluir=None):
    return '<nav class="mods" aria-label="Guias por problema">' + "".join(
        f'<a class="mod" href="{g["rota"]}"><span>{g["curto"]}</span>{SETA}</a>' for g in GUIAS if g["id"] != excluir) + "</nav>"


def fontes_html(fontes):
    links = [f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in fontes]
    juntas = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " e " + links[-1]
    return f'{"Fonte" if len(links) == 1 else "Fontes"}: {juntas}, da DJI, {"consultado" if len(links) == 1 else "consultados"} em dezembro de 2026.'


def artigo_ld(g):
    url = DOMINIO + g["rota"]
    return {"@context": "https://schema.org", "@type": "Article", "@id": url + "#artigo", "headline": g["titulo"], "description": g["desc"],
            "url": url, "inLanguage": "pt-BR", "datePublished": GUIA_PUBLICADO, "dateModified": date.today().isoformat(),
            "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": {"@id": url + "#pagina"},
            "image": f'{DOMINIO}/assets/img/fotos/{g["capa"][0]}-largo-1600.webp',
            "citation": [u for _, u in g["fontes"]], "about": "Manutenção de drones agrícolas"}


def pag_guia(g):
    ctx = "guia-" + g["id"]
    corpo = cabeca(g["h1"][0], g["h1"][1], g["lead"], ctx, g["curto"], g["capa"][0], g["capa"][1], meio=("Guias", "/guias"))
    etapas = "".join(f'<li class="rv" style="--i:{i}"><b>{t}</b><p>{d}</p></li>' for i, (t, d) in enumerate(g["passos"]))
    corpo += f'<section class="secao secao--branca"><div class="wrap estreito">{tit(*g["tit_passos"])}<ol class="etapas">{etapas}</ol></div></section>'
    corpo += f'<section class="secao"><div class="wrap">{tit(*g["tit_causas"])}{lista_blocos(g["causas"])}</div></section>'
    linhas = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in g["dji"])
    corpo += f'''<section class="secao secao--branca"><div class="wrap">{tit("O que a DJI", "orienta")}
<p class="sub sub--centro">Tirado do material oficial da DJI, quase todo do manual do T50 e do T25. Para outros modelos, confira o manual do seu drone.</p>
<div class="ficha ficha--so"><div><dl>{linhas}</dl><p class="ficha__fonte">{fontes_html(g["fontes"])}</p></div></div></div></section>'''
    corpo += f'<section class="secao"><div class="wrap">{tit("Outros", "problemas comuns")}{guias_pills(g["id"])}</div></section>'
    corpo += perguntas_html(g["faq"]) + chamada(*g["chamada"], ctx + "-final")
    lds = (ld(artigo_ld(g)) + ld(faq_ld(g["faq"]))
           + ld(migalhas_ld([("Início", "/"), ("Guias", "/guias"), (g["curto"], g["rota"])])))
    return pagina(f'{g["titulo"]} | Rotor Agro', g["desc"], corpo, g["rota"], lds)


GUIAS_CARDS = [(g["icone"], g["card"][0], g["card"][1], g["rota"]) for g in GUIAS] + [
    ("diagnostico", "Bateria durando pouco", "Autonomia caindo ou erro de bateria no aplicativo. Como funciona o teste.", "/conserto-de-bateria-de-drone")]
GUIAS_DESC = "Guias para problemas comuns em drones agrícolas: bateria estufada, erro de radar, vazão baixa, queda e motor com barulho, com o que a DJI orienta."


def pag_guias():
    corpo = cabeca("Guias de problemas", "em drones agrícolas", "O que fazer quando o drone ou a bateria dão problema no campo, com o que a DJI orienta e o que a oficina confere.",
                   "guias", "Guias", "diagnostico", "Diagnóstico de drone agrícola no computador da oficina")
    cards = "".join(f'''<a class="bloco bloco--link rv" style="--i:{n}" href="{u}"><span class="bloco__ic">{icone(i)}</span><h3>{t}</h3><p>{d}</p><span class="bloco__mais">Ler o guia {SETA}</span></a>'''
                    for n, (i, t, d, u) in enumerate(GUIAS_CARDS))
    corpo += f'<section class="secao"><div class="wrap">{tit("Qual é", "o problema?")}<div class="blocos">{cards}</div></div></section>'
    corpo += como() + chamada("Não achou", "o seu problema?", "Mande o modelo do drone e o que está acontecendo.", "guias-final")
    lista = {"@context": "https://schema.org", "@type": "ItemList", "name": "Guias de problemas em drones agrícolas",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["titulo"], "url": DOMINIO + g["rota"]} for i, g in enumerate(GUIAS)]}
    lds = ld(lista) + ld(migalhas_ld([("Início", "/"), ("Guias", "/guias")]))
    return pagina("Guias de problemas em drones agrícolas | Rotor Agro", GUIAS_DESC, corpo, "/guias", lds)
