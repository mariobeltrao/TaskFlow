"""Seção da capa — conceito 'cartão-postal de férias' (substitui a capa anterior)."""

SOL = """<svg viewBox="0 0 120 120"><g stroke="#013380" stroke-width="7" stroke-linecap="round" fill="none">
  <path d="M60 8v14M60 98v14M8 60h14M98 60h14M23 23l10 10M87 87l10 10M97 23L87 33M33 87L23 97"/></g>
  <circle cx="60" cy="60" r="26" fill="#FFFFFF" stroke="#013380" stroke-width="7"/></svg>"""

BRILHO = '<svg viewBox="0 0 40 40" class="brilho {cls}"><path d="M20 0c2 12 8 18 20 20-12 2-18 8-20 20-2-12-8-18-20-20 12-2 18-8 20-20z"/></svg>'

CAPA_HTML = f"""
  <svg class="textura" width="1080" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
  <svg class="rota" viewBox="0 0 1080 1350" fill="none"><path d="M-20 420C120 300 200 210 360 250" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="18 16" stroke-linecap="round" opacity=".55"/>
    <path d="M820 1180c120 20 210-20 280-90" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="18 16" stroke-linecap="round" opacity=".55"/></svg>
  {BRILHO.format(cls="b1")}{BRILHO.format(cls="b2")}{BRILHO.format(cls="b3")}

  <div class="c-topo"><img src="assets/logo-unipe-negativa.png" alt="UNIPÊ - Centro Universitário de João Pessoa"></div>
  <span class="contador c-cont">1/8</span>

  <div class="adesivo">{SOL}</div>

  <div class="postal">
    <div class="p-esq">
      <p class="p-kicker">Semestre 2026.2 · encerrado</p>
      <p class="p-boas">BOAS</p>
      <p class="p-ferias">FÉRIAS</p>
      <svg class="sublinha" viewBox="0 0 400 30"><path d="M6 22C120 4 260 2 394 14" stroke="#FED500" stroke-width="12" fill="none" stroke-linecap="round"/></svg>
      <p class="p-script">missão cumprida!</p>
    </div>
    <div class="p-dir">
      <div class="selo"><svg class="selo-bg" viewBox="0 0 170 200"><rect width="170" height="200" fill="#FED500"/><g fill="#FFFFFF"><circle cx="10.0" cy="0" r="6"/><circle cx="10.0" cy="200" r="6"/><circle cx="28.8" cy="0" r="6"/><circle cx="28.8" cy="200" r="6"/><circle cx="47.5" cy="0" r="6"/><circle cx="47.5" cy="200" r="6"/><circle cx="66.2" cy="0" r="6"/><circle cx="66.2" cy="200" r="6"/><circle cx="85.0" cy="0" r="6"/><circle cx="85.0" cy="200" r="6"/><circle cx="103.8" cy="0" r="6"/><circle cx="103.8" cy="200" r="6"/><circle cx="122.5" cy="0" r="6"/><circle cx="122.5" cy="200" r="6"/><circle cx="141.2" cy="0" r="6"/><circle cx="141.2" cy="200" r="6"/><circle cx="160.0" cy="0" r="6"/><circle cx="160.0" cy="200" r="6"/><circle cx="0" cy="10" r="6"/><circle cx="170" cy="10" r="6"/><circle cx="0" cy="28" r="6"/><circle cx="170" cy="28" r="6"/><circle cx="0" cy="46" r="6"/><circle cx="170" cy="46" r="6"/><circle cx="0" cy="64" r="6"/><circle cx="170" cy="64" r="6"/><circle cx="0" cy="82" r="6"/><circle cx="170" cy="82" r="6"/><circle cx="0" cy="100" r="6"/><circle cx="170" cy="100" r="6"/><circle cx="0" cy="118" r="6"/><circle cx="170" cy="118" r="6"/><circle cx="0" cy="136" r="6"/><circle cx="170" cy="136" r="6"/><circle cx="0" cy="154" r="6"/><circle cx="170" cy="154" r="6"/><circle cx="0" cy="172" r="6"/><circle cx="170" cy="172" r="6"/><circle cx="0" cy="190" r="6"/><circle cx="170" cy="190" r="6"/></g><rect x="16" y="16" width="138" height="168" fill="none" stroke="#013380" stroke-width="4"/></svg><div class="selo-in">{SOL}<span>2027.1</span></div></div>
      <svg class="carimbo" viewBox="0 0 200 200"><g fill="none" stroke="#013380" stroke-width="5" opacity=".8">
        <circle cx="100" cy="100" r="80"/><circle cx="100" cy="100" r="62"/></g>
        <text x="100" y="94" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="#013380" opacity=".8">28 NOV</text>
        <text x="100" y="124" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" fill="#013380" opacity=".8">2026</text></svg>
      <div class="end">
        <p><span>Para:</span> <i>turma de Medicina</i></p>
        <p><span>De:</span> <i>UNIPÊ</i></p>
      </div>
    </div>
  </div>

  <p class="c-script">e fica ligado no <b>calendário 2027.1</b></p>
  <svg class="c-sub" viewBox="0 0 520 30"><path d="M6 20C170 6 350 4 514 16" stroke="#FED500" stroke-width="9" fill="none" stroke-linecap="round"/></svg>
  <div class="arraste c-arr">arraste <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>
"""

CAPA_CSS = """
  .slide{padding:0;}
  .conteudo{display:block;}
  .textura{position:absolute;inset:0;opacity:.07;pointer-events:none;}
  .rota{position:absolute;inset:0;width:1080px;height:1350px;}
  .brilho{position:absolute;fill:var(--amarelo);}
  .b1{width:46px;height:46px;left:930px;top:300px;}
  .b2{width:28px;height:28px;left:990px;top:370px;}
  .b3{width:36px;height:36px;left:110px;top:1150px;}
  .c-topo{position:absolute;top:80px;left:0;right:0;display:flex;justify-content:center;}
  .c-topo img{height:96px;}
  .c-cont{position:absolute;top:96px;right:80px;color:var(--amarelo);}
  .adesivo{position:absolute;left:90px;top:250px;width:150px;height:150px;border-radius:50%;background:var(--amarelo);
    display:grid;place-items:center;transform:rotate(-12deg);z-index:4;box-shadow:0 10px 0 rgba(0,0,0,.18);}
  .adesivo svg{width:104px;height:104px;}

  .postal{position:absolute;left:70px;top:330px;width:940px;height:600px;background:var(--branco);color:var(--azul);
    border-radius:28px;transform:rotate(-5deg);display:flex;padding:56px 50px 50px 60px;box-shadow:0 24px 0 rgba(0,0,0,.18);z-index:3;}
  .p-esq{flex:0 0 530px;border-right:4px dashed var(--azul);padding-right:30px;position:relative;}
  .p-kicker{font:800 22px/1 var(--f-corpo);letter-spacing:.14em;text-transform:uppercase;}
  .p-boas{font:400 136px/.9 "Anton",sans-serif;margin-top:20px;letter-spacing:.01em;}
  .p-ferias{margin-top:62px;font:400 184px/.88 "Anton",sans-serif;letter-spacing:.01em;}
  .sublinha{width:440px;height:34px;margin-top:2px;}
  .p-script{font:700 58px/1 "Caveat",cursive;margin-top:8px;transform:rotate(-3deg);transform-origin:left;}
  .p-dir{flex:1;position:relative;padding-left:34px;}
  .selo{position:absolute;right:0;top:0;width:170px;height:200px;}
  .selo-bg{position:absolute;inset:0;width:100%;height:100%;}
  .selo-in{position:absolute;inset:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;}
  .selo-in svg{width:96px;height:96px;}
  .selo-in span{font:400 34px/1 "Anton",sans-serif;}
  .carimbo{position:absolute;right:110px;top:120px;width:170px;height:170px;transform:rotate(-14deg);}
  .end{position:absolute;left:34px;right:0;bottom:6px;display:flex;flex-direction:column;gap:22px;}
  .end p{border-bottom:3px solid var(--cinza);padding-bottom:6px;display:flex;align-items:baseline;gap:12px;}
  .end span{font:800 20px/1 var(--f-corpo);letter-spacing:.12em;text-transform:uppercase;}
  .end i{font:700 44px/1 "Caveat",cursive;font-style:normal;}

  .c-script{position:absolute;left:0;right:0;top:1030px;text-align:center;font:700 74px/1 "Caveat",cursive;color:var(--branco);transform:rotate(-3deg);}
  .c-script b{color:var(--amarelo);font-weight:700;}
  .c-sub{position:absolute;left:300px;top:1118px;width:560px;height:34px;transform:rotate(-3deg);}
  .bg-azul .c-arr{position:absolute;right:80px;bottom:80px;color:var(--amarelo);}
  .ponte.dir{display:none;}
"""
