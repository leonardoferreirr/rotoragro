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

FAQ_HOME = [
    ("Vocês atendem drone comprado em qualquer revenda?", "Sim. A Rotor Agro faz a manutenção de drones agrícolas de qualquer revenda. O que importa é o modelo, não onde ele foi comprado."),
    ("Quais drones vocês consertam?", "Drones de pulverização DJI Agras (" + ", ".join(m.split()[-1] for m in MODELOS if m.startswith("DJI"))[::-1].replace(" ,", " e ", 1)[::-1] + ") e XAG (" + " e ".join(m.split()[-1] for m in MODELOS if m.startswith("XAG")) + "), além das baterias e dos carregadores desses modelos."),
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
    corpo += f'''<section class="secao"><div class="wrap">{tit("Os defeitos que mais", "chegam na oficina")}{lista_blocos(DEFEITOS_DRONE)}</div></section>'''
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
    ("Bateria estufada tem conserto?", "Na maioria dos casos, não vale o risco. A bateria estufada deve sair de uso. A gente avalia e orienta o descarte correto."),
    ("Quanto dura uma bateria de drone agrícola?", "Depende do modelo e do uso. O fabricante informa o número de ciclos esperado, e o teste mostra quanto da vida útil ainda resta."),
    ("Vocês testam o carregador também?", "Sim. Carregador com defeito encurta a vida da bateria, então ele entra no teste quando você manda junto."),
    ("Bateria de drone com erro no aplicativo tem conserto?", "Depende da causa. Diferença de tensão entre as células, conector com mau contato e falha de comunicação podem ter solução. Célula danificada e bateria estufada devem sair de uso. O teste mostra qual é o caso antes de você gastar com o conserto."),
    ("Como guardar a bateria do drone na entressafra?", "Em local seco, fresco e longe do sol, sem deixar a bateria totalmente cheia nem totalmente vazia por meses. Antes de voltar ao campo, vale testar a saúde e o equilíbrio das células."),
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
# Números da ficha técnica oficial da DJI (ag.dji.com/pt-br/<modelo>/specs), conferidos em 04/12/2026.
# Nada aqui vem de revendedor: ciclos de bateria e compatibilidade entre baterias de modelos diferentes ficam de fora até a DJI publicar.
def faq_revenda(curto):
    if ATENDE_QUALQUER_REVENDA:
        return (f"Vocês consertam DJI Agras {curto} comprado em qualquer revenda?", f"Sim. O que importa é o modelo, não onde o drone foi comprado. A Rotor Agro atende {curto} de todo o Brasil.")
    return (f"Vocês atendem DJI Agras {curto} de outros estados?", f"Sim. A Rotor Agro atende {curto} de todo o Brasil. Chame no WhatsApp para combinar como o drone chega até a oficina e volta para você.")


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
         ("O T100 está com erro de radar ou não desviou de um obstáculo. O que pode ser?", "Sujeira ou dano no radar, no radar laser ou nas câmeras, cabo ou conector com falha, ou problema de calibração. A DJI lembra que o sistema precisa de luz adequada para enxergar, não desvia de objetos em movimento e que fio e estai de poste devem ser marcados como obstáculo no aplicativo. No diagnóstico a gente encontra a causa e passa o orçamento antes de consertar."),
         ("A bateria do T100 é a mesma do T50?", "Não. O T50 usa a DB1560, com 30.000 mAh e cerca de 12,1 kg. O T100 usa a DB2160 ou a DB2212, as duas com 41.000 mAh e perto de 15 kg. Antes de comprar bateria, confira o modelo no rótulo."),
     ]},
    {"id": "t50", "nome": "DJI Agras T50", "curto": "T50", "rota": "/manutencao-dji-agras-t50",
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "foto": ("agras-t50", "DJI Agras T50 pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t50/specs",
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
         ("Qual é a bateria do DJI Agras T50?", "É a bateria de voo inteligente DB1560, com 30.000 mAh, 52,22 V e cerca de 12,1 kg. Segundo a DJI, o carregador C10000 carrega uma DB1560 por completo em 9 a 12 minutos."),
         ("O T50 está com erro de radar ou de visão. O que pode ser?", "Sujeira ou dano no sensor, cabo ou conector com falha, ou problema de calibração. A DJI lembra que a visão binocular precisa estar limpa e sem obstrução para funcionar. No diagnóstico a gente encontra a causa e passa o orçamento antes de consertar."),
         ("Quantas cargas a bateria do T50 aguenta?", "Depende do uso, da temperatura e de como ela é carregada e guardada. Por isso o teste mede quanto da capacidade original ainda resta e se as células estão equilibradas, que é o que mostra se ela aguenta mais uma safra."),
     ]},
    {"id": "t40", "nome": "DJI Agras T40", "curto": "T40", "rota": "/manutencao-dji-agras-t40",
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "foto": None,
     "fonte": "https://www.dji.com/br/t40/specs",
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
         ("Carga da bateria", "De 9 a 12 minutos no gerador D12000iE"),
         ("Voo pairado", "18 minutos sem carga e 7 minutos pulverizando com carga total, em teste da DJI ao nível do mar"),
         ("Controle", "Controle inteligente com tela de 7,02 polegadas, o mesmo do T20P"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T40?", "É a bateria de voo inteligente do T40, modelo BAX601, com 30.000 mAh, 52,22 V e cerca de 12 kg. Segundo a DJI, no gerador D12000iE ela carrega por completo em 9 a 12 minutos."),
         ("O T40 aceita o kit de quatro aspersores do T50?", "Não. A DJI informa que o T40 não suporta o kit opcional de bico centrífugo e não é compatível com o sistema de pulverização do T50. Peça de pulverização precisa ser a do modelo certo."),
         ("O T40 está voando menos tempo que antes. É a bateria?", "Pode ser. Nos testes da DJI, ao nível do mar, o T40 paira 18 minutos sem carga e 7 minutos pulverizando com carga total. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar uma nova. Se ela estiver boa, o diagnóstico olha motores e hélices."),
     ]},
    {"id": "t30", "nome": "DJI Agras T30", "curto": "T30", "rota": "/manutencao-dji-agras-t30",
     "capa": ("oficina", "Bancada da oficina com um drone agrícola em conserto"),
     "foto": ("agras-t30", "DJI Agras T30 pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t30/specs",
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
         ("Carga da bateria", "De 9 a 12 minutos na estação D9000i ou no carregador inteligente do T30"),
         ("Voo pairado", "20,5 minutos com 36,5 kg e 7,8 minutos com 66,5 kg de peso de decolagem"),
         ("Proteção", "IP67 no drone e IP54 na bateria"),
         ("Controle", "RM500-ENT, com tela de 5,5 polegadas, o mesmo do T10"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T30?", "É a bateria de voo inteligente BAX501, com 29.000 mAh, 51,8 V e cerca de 10,1 kg. Segundo a DJI, a estação D9000i e o carregador inteligente do T30 carregam uma bateria por completo em 9 a 12 minutos."),
         ("O T30 está pulverizando menos que antes. O que pode ser?", "Bico entupido ou gasto, filtro sujo, desgaste na bomba de êmbolo ou fluxômetro descalibrado. Com os 16 bicos padrão, a DJI informa vazão máxima de 7,2 L/min. Se o seu fica bem abaixo disso, o diagnóstico mede a bomba, o fluxômetro e cada bico."),
         ("Quanto tempo o T30 voa com uma bateria?", "Nos testes da DJI, com a bateria de 29.000 mAh, o T30 paira 20,5 minutos com 36,5 kg de peso de decolagem e 7,8 minutos com 66,5 kg. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar outra."),
     ]},
    {"id": "t25", "nome": "DJI Agras T25", "curto": "T25", "rota": "/manutencao-dji-agras-t25",
     "capa": ("bateria", "Bateria de drone agrícola sendo testada com multímetro"),
     "foto": None,
     "fonte": "https://ag.dji.com/pt-br/t25/specs",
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
         ("Bateria", "DB800, com 15.000 mAh, 52,22 V e cerca de 6,6 kg"),
         ("Carregador", "C8000, que carrega uma DB800 em 9 a 12 minutos"),
         ("Controle", "RM700B, com tela de 7,02 polegadas"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T25?", "É a bateria de voo inteligente DB800, com 15.000 mAh, 52,22 V e cerca de 6,6 kg. Segundo a DJI, o carregador C8000 carrega uma DB800 em 9 a 12 minutos."),
         ("A bateria do T25 é a mesma do T20P?", "Não. O T25 usa a DB800, com 15.000 mAh e cerca de 6,6 kg. O T20P usa a BAX601 de 13.000 mAh, com cerca de 6 kg. Antes de comprar bateria, confira o modelo no rótulo."),
         ("O T25 está com vazão baixa. O que pode ser?", "Aspersor ou filtro sujo, bomba gasta, mangueira com vazamento ou calibração errada. Segundo a DJI, as 2 bombas do T25 chegam a 16 L/min com 2 aspersores. Se o seu fica bem abaixo disso, o diagnóstico mede a vazão real e encontra a causa antes de trocar qualquer peça."),
     ]},
    {"id": "t20p", "nome": "DJI Agras T20P", "curto": "T20P", "rota": "/manutencao-dji-agras-t20p",
     "capa": ("helice", "Técnico trocando a hélice de um drone agrícola"),
     "foto": ("agras-t20p", "DJI Agras T20P pousado no chão"),
     "fonte": "https://ag.dji.com/pt-br/t20p/specs",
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
         ("Carga da bateria", "De 9 a 12 minutos no gerador D6000i ou no carregador CSX602-4500"),
         ("Voo pairado", "14,5 minutos sem carga e 7 minutos pulverizando com carga total, em teste da DJI ao nível do mar"),
         ("Controle", "RM700, com tela de 7,02 polegadas, o mesmo do T40"),
     ],
     "faq": [
         ("Qual é a bateria do DJI Agras T20P?", "É a bateria de voo inteligente do T20P, modelo BAX601, com 13.000 mAh, 52,22 V e cerca de 6 kg. Segundo a DJI, no gerador D6000i ou no carregador CSX602-4500 ela carrega por completo em 9 a 12 minutos."),
         ("A bateria do T20P é a mesma do T25 ou do T40?", "Não. O T20P usa a BAX601 de 13.000 mAh, com cerca de 6 kg. O T25 usa a DB800, de 15.000 mAh, e o T40 usa uma BAX601 de 30.000 mAh, com cerca de 12 kg. Antes de comprar bateria, confira o modelo no rótulo."),
         ("Quanto tempo o T20P voa com uma bateria?", "Nos testes da DJI, ao nível do mar, com vento fraco e 25 °C, o T20P paira 14,5 minutos sem carga e 7 minutos pulverizando com carga total. Se o seu fica bem abaixo disso em condições parecidas, vale testar a bateria antes de comprar outra."),
     ]},
]
FICHAS = {m["rota"]: (m["nome"], m["fonte"], m["ficha"]) for m in MODPAG}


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
    corpo += f'''<section class="secao secao--branca"><div class="wrap">{tit("Ficha técnica", "do " + c)}
<p class="sub sub--centro">Os números oficiais da DJI que mais aparecem no conserto e no teste de bateria.</p>
<div class="ficha{"" if foto_ else " ficha--so"}">{foto_}<div><dl>{linhas}</dl>
<p class="ficha__fonte">Fonte: <a href="{m["fonte"]}" target="_blank" rel="noopener">ficha técnica do {nome} no site da DJI</a>, consultada em dezembro de 2026.</p></div></div></div></section>'''
    faq = [faq_revenda(c), *m["faq"], *(P[q] for q in ("O orçamento sai", "Quanto tempo"))]
    corpo += revisao() + perguntas_html(faq) + chamada(f"Seu {c}", "está parado?", "Mande o que está acontecendo. Uma foto do erro no aplicativo ou um vídeo já ajudam no diagnóstico.", ctx + "-final")
    lds = (ld(servico_ld(f"Manutenção do {nome}", m["rota"], m["desc"])) + ld(faq_ld(faq))
           + ld(migalhas_ld([("Início", "/"), ("Manutenção de drones agrícolas", "/manutencao-de-drones-agricolas"), (nome, m["rota"])])))
    return pagina(f"Manutenção e conserto do {nome} | Rotor Agro", m["desc"], corpo, m["rota"], lds)
