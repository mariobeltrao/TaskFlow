"""Gera slide-01.html ... slide-08.html — Boas férias + Calendário Acadêmico 2027.1 (Medicina UNIPÊ)."""
from pathlib import Path

OUT = Path(__file__).parent
TOTAL = 8

PONTE = '<svg viewBox="0 0 100 100" class="{cls}"><path d="M50 0a50 50 0 1 0 0.01 0Z"/></svg>'
SETA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
I = {
    "salvar": '<path d="M6 3h12v18l-6-4-6 4z"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}


def icone(nome):
    return f'<div class="icone"><svg viewBox="0 0 24 24">{I[nome]}</svg></div>'


def logo(cor="negativa"):
    return f'<div class="logo-card"><img src="assets/logo-unipe-{cor}.png" alt="UNIPÊ - Centro Universitário de João Pessoa"></div>'


def pagina(n, bg, conteudo, extra_css="", swipe=True, chrome=True):
    ponte_esq = PONTE.format(cls="ponte esq") if n > 1 else ""
    ponte_dir = PONTE.format(cls="ponte dir") if n < TOTAL else ""
    arraste = f'<div class="arraste">arraste {SETA}</div>' if swipe else ""
    topo = f'<header class="topo"><span class="marca"><b>Medicina</b> · UNIPÊ</span><span class="contador">{n}/{TOTAL}</span></header>'
    rodape = f'<footer class="rodape"><span class="tracejado"></span>{arraste}</footer>'
    html = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Boas férias · Calendário 2027.1 — slide {n:02d}</title>
<link rel="stylesheet" href="styles.css">
<style>{extra_css}</style>
</head><body>
<main class="slide {bg}">
  {ponte_esq}{ponte_dir}
  {topo if chrome else ""}
  <section class="conteudo">{conteudo}</section>
  {rodape if chrome else ""}
</main>
</body></html>
"""
    (OUT / f"slide-{n:02d}.html").write_text(html, encoding="utf-8")


# ---------- 1 — CAPA (estilo diferente: título gigante + faixa amarela em pílula) ----------
ilustra = (OUT / "assets" / "ferias.svg").read_text(encoding="utf-8")
pagina(1, "bg-azul", f"""
  <div class="c-topo">{logo()}<span class="contador">1/{TOTAL}</span></div>
  <p class="c-kicker">Semestre 2026.2 encerrado ✓</p>
  <h1 class="c-titulo">Boas<br><span class="destaque">férias</span><span class="cursor">_</span></h1>
  <div class="faixa">
    <p class="f-pre">Mas fica ligado no</p>
    <p class="f-tit">Calendário<br>2027.1</p>
    <div class="arraste f-arr">arraste {SETA}</div>
  </div>
  <div class="ilustra">{ilustra}</div>
""", chrome=False, extra_css="""
  .slide{padding:0;}
  .conteudo{justify-content:flex-start;padding:80px;}
  .c-topo{display:flex;justify-content:space-between;align-items:center;}
  .c-topo .logo-card img{height:96px;}
  .c-topo .contador{color:var(--amarelo);}
  .c-kicker{margin-top:110px;font:700 30px/1 var(--f-corpo);letter-spacing:.12em;text-transform:uppercase;color:var(--cinza);}
  .c-titulo{font-size:250px;line-height:.86;letter-spacing:-.04em;margin-top:26px;}
  .faixa{position:absolute;left:-40px;bottom:-60px;width:780px;height:520px;background:var(--amarelo);color:var(--azul);
    border-radius:0 260px 0 0;padding:70px 0 0 120px;}
  .f-pre{font:700 36px/1 var(--f-corpo);}
  .f-tit{font:800 92px/.95 var(--f-titulo);font-variation-settings:"opsz" 96;letter-spacing:-.02em;margin-top:18px;}
  .bg-azul .f-arr{color:var(--azul);margin-top:44px;font-size:26px;}
  .ilustra{position:absolute;right:10px;bottom:50px;width:470px;height:470px;}
  .ilustra svg{width:100%;height:100%;}
  .ponte.dir{display:none;}
""")

# ---------- 2 — MENSAGEM ----------
pagina(2, "bg-azul", """
  <span class="tag">Missão cumprida</span>
  <h2>Última prova feita<span class="cursor">_</span></h2>
  <p class="corpo">Agora é hora de <strong>descansar</strong>, recarregar as energias e curtir quem você ama.</p>
  <p class="corpo" style="margin-top:32px;color:var(--cinza)">Mas já deixa anotado: o semestre 2027.1 começa logo ali. Arraste e confira as datas.</p>
""", extra_css=".corpo{font-size:44px;}")


# ---------- 3 a 6 — MESES ----------
def mes(n, tag, titulo, num, eventos, nota=""):
    linhas = "".join(
        f'<li class="{"fer" if f else ""}"><span class="dt">{d}</span><span class="ev">{e}</span></li>'
        for d, e, f in eventos)
    pagina(n, "bg-azul", f"""
  <span class="marca-agua">{num}</span>
  <span class="tag">{tag}</span>
  <h2>{titulo}<span class="cursor">_</span></h2>
  <ul class="agenda">{linhas}</ul>
  <p class="legenda-cor"><i class="ac"></i>Acadêmico <i class="fe"></i>Feriado / sem atividades{nota}</p>
""", extra_css="""
  .marca-agua{position:absolute;right:-30px;top:-60px;font:800 520px/1 var(--f-titulo);font-variation-settings:"opsz" 96;
    color:rgba(255,255,255,.05);letter-spacing:-.05em;z-index:-1;}
  h2{font-size:104px;margin-bottom:40px;}
  .agenda{list-style:none;display:flex;flex-direction:column;gap:18px;}
  .agenda li{display:flex;align-items:center;gap:28px;background:rgba(255,255,255,.07);border-radius:20px;padding:18px 24px 18px 18px;}
  .dt{flex:0 0 250px;text-align:center;background:var(--amarelo);color:var(--azul);border-radius:14px;padding:16px 8px;
    font:800 38px/1.05 var(--f-titulo);font-variation-settings:"opsz" 96;}
  .fer .dt{background:var(--cinza);}
  .ev{font:600 34px/1.25 var(--f-corpo);}
  .ev small{display:block;font:500 26px/1.3 var(--f-corpo);color:var(--cinza);margin-top:4px;}
  .legenda-cor{margin-top:34px;font:600 24px/1 var(--f-corpo);color:var(--cinza);display:flex;align-items:center;gap:12px;}
  .legenda-cor i{display:inline-block;width:22px;height:22px;border-radius:6px;}
  .legenda-cor .ac{background:var(--amarelo);} .legenda-cor .fe{background:var(--cinza);margin-left:22px;}
""")


mes(3, "Fevereiro", "Começou<span class=\"destaque\">!</span>", "02", [
    ("01/02", "Início do Internato", False),
    ("04/02", "Início das aulas 2027.1<small>Do P1 ao P7</small>", False),
    ("04/02", "Recepção dos ingressantes<small>Auditório, às 8h30</small>", False),
    ("08, 09 e 10/02", "Feriado de Carnaval", True),
])
mes(4, "Março e abril", "<span class=\"destaque\">1ª</span> avaliação", "04", [
    ("25 e 26/03", "Feriado da Semana Santa", True),
    ("03/04 a 08/05", "1ª avaliação de aprendizagem", False),
    ("21/04", "Feriado de Tiradentes", True),
    ("30/04", "Tempo de estudo<small>Sem atividades marcadas</small>", True),
])
mes(5, "Maio", "Respira e <span class=\"destaque\">inova</span>", "05", [
    ("01/05", "Feriado do Dia do Trabalhador", True),
    ("07/05", "III MED INOVA<small>Sem atividades acadêmicas</small>", True),
    ("13/05", "Tempo de estudo<small>Sem atividades marcadas</small>", True),
    ("27 e 28/05", "Feriado de Corpus Christi", True),
])
mes(6, "Junho", "Reta <span class=\"destaque\">final</span>", "06", [
    ("05/06", "Prova Integrada", False),
    ("07 a 12/06", "Reposição das avaliações de aprendizagem", False),
    ("14 a 18/06", "Avaliação final", False),
    ("24/06", "Feriado de São João", True),
    ("30/06", "Encerramento do semestre 2027.1", False),
])

# ---------- 7 — EMOCIONAL ----------
pagina(7, "bg-claro", """
  <svg class="sol" viewBox="0 0 120 120"><g stroke="#013380" stroke-width="6" stroke-linecap="round" fill="none">
    <path d="M60 4v14M60 102v14M4 60h14M102 60h14M20 20l10 10M90 90l10 10M100 20L90 30M30 90l-10 10"/></g>
    <circle cx="60" cy="60" r="28" fill="#FED500" stroke="#013380" stroke-width="6"/></svg>
  <h2 class="frase">Descanse, aproveite e volte com <span class="sub">tudo</span> em 2027.1<span class="cursor">_</span></h2>
  <p class="corpo assina">Você merece essa pausa. A gente se vê em fevereiro!</p>
""", extra_css="""
  .sol{width:140px;height:140px;margin-bottom:40px;}
  .frase{font-size:108px;line-height:1.0;max-width:900px;}
  .frase .sub{background:var(--amarelo);padding:0 14px;border-radius:10px;}
  .assina{font-weight:700;margin-top:36px;}
""")

# ---------- 8 — CTA ----------
pagina(8, "bg-azul", f"""
  <span class="tag">Até 2027.1</span>
  <h1 class="cta-h1">Boas <span class="destaque">férias!</span><span class="cursor">_</span></h1>
  <p class="corpo resumo">As aulas voltam em <strong>04/02/2027</strong>.</p>
  <ul class="acoes">
    <li>{icone("salvar")}<span><b>Salve este post</b> para consultar o calendário</span></li>
    <li>{icone("share")}<span><b>Compartilhe</b> com sua turma</span></li>
  </ul>
  <div class="cta-base">{logo()}<span class="hash">#SouUNIPÊ</span></div>
""", swipe=False, extra_css="""
  .cta-h1{font-size:150px;}
  .resumo{margin:36px 0 48px;font-size:42px;}
  .acoes{list-style:none;display:flex;flex-direction:column;gap:22px;}
  .acoes li{display:flex;align-items:center;gap:30px;background:rgba(255,255,255,.08);border-left:8px solid var(--amarelo);border-radius:20px;padding:24px 30px;}
  .acoes span{font:500 34px/1.25 var(--f-corpo);}
  .acoes b{font-weight:800;color:var(--amarelo);}
  .acoes .icone{flex-basis:84px;height:84px;}
  .cta-base{display:flex;align-items:center;justify-content:space-between;margin-top:56px;}
  .hash{color:var(--amarelo);font:800 40px/1 var(--f-titulo);font-variation-settings:"opsz" 96;}
""")

print("ok")
