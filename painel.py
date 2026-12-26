"""Relatório offline. O HTML contém apenas a tabela e os textos locais."""
from html import escape
from pathlib import Path

def mostrar(numero, titulo, area, indicadores, colunas, linhas, pergunta, resposta):
    def h(x):
        return escape(str(x))

    cards = ''.join(f'<div><small>{h(k)}</small><b>{h(v)}</b></div>' for k,v in indicadores)
    header = ''.join(f'<th>{h(c)}</th>' for c in colunas)
    body = ''
    print(titulo)
    print(' | '.join(colunas))
    for row in linhas:
        print(' | '.join(map(str, row)))
        body += '<tr>' + ''.join(f'<td>{h(c)}</td>' for c in row) + '</tr>'
    cor = ['#48dfc3','#ffb366','#72cef7','#7cdef0','#ffc36d','#bcb6ff','#75e6b0'][numero-1]
    pagina = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:auto;background:#0c1729;color:#eff7ff;font:17px/1.48 Arial,sans-serif}
main{max-width:1100px;margin:auto;padding:35px 45px}
header,.barra,.nums{display:flex;align-items:center;justify-content:space-between;gap:14px}
header{font:bold 14px monospace;letter-spacing:1.4px;color:var(--cor)}
h1{font-size:36px;letter-spacing:-1.1px;margin:20px 0 17px}
.nums div{background:#152842;border-radius:9px;padding:16px 20px;flex:1}
small{color:#c0cfe0;font-size:15px}.nums b{display:block;font-size:25px;color:var(--cor);margin-top:5px}
.barra{margin:22px 0 12px}input{background:#0c1729;border:1px solid #627594;color:white;font-size:16px;padding:9px;border-radius:7px;max-width:52%}
.roll{overflow:auto}table{border-collapse:collapse;text-align:left;width:100%;white-space:nowrap}
td,th{padding:12px 14px;border-bottom:1px solid #2a405a}
th{color:#b4cae4;font-size:14px;background:#162842}
td:first-child{font-family:monospace;color:var(--cor);font-size:16px}
details{border-left:3px solid var(--cor);padding:15px 18px;background:#14263c;margin-top:23px}
summary{cursor:pointer;font-weight:bold}p{margin:10px 0 0;color:#d7e4f2}
footer{margin-top:18px;color:#97b2cb;font-size:14px}
@media(max-width:680px){main{padding:20px 14px}.nums{flex-wrap:wrap}.nums div{min-width:125px;padding:10px}h1{font-size:27px}.nums b{font-size:21px}header{font-size:12px}}
</style>"""
    pagina += f"""<title>{h(titulo)}</title><main style="--cor:{cor}">
<header><span>BRUNO NUNES &nbsp; / &nbsp; LAB 0{numero}</span><span>{h(area)}</span></header>
<h1>{h(titulo)}</h1><section class="nums">{cards}</section>
<div class="barra"><strong>Resultados · <span id="total">{len(linhas)}</span></strong>
<input type="search" placeholder="Filtrar linhas" aria-label="Filtrar linhas"></div>
<div class="roll"><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>
<details><summary>{h(pergunta)}</summary><p>{h(resposta)}</p></details>
<footer>Estudo independente com dados de laboratório &nbsp; · &nbsp; O filtro altera apenas a tabela.</footer></main>"""
    pagina += """<script>
document.querySelector('input').oninput=e=>{
 let n=0
 document.querySelectorAll('tbody tr').forEach(r=>{
   r.hidden=!r.textContent.toLowerCase().includes(e.target.value.toLowerCase().trim())
   if(!r.hidden)n++
 })
 document.querySelector('#total').textContent=n
}
</script></html>"""
    Path('resultado.html').write_text(pagina,encoding='utf-8')
    print('Abra resultado.html para ver a tabela e responder à pergunta.')
