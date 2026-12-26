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
    pagina = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;background:#f4f5f7;color:#171a20;font:17px/1.46 Arial,Helvetica,sans-serif}
main{max-width:1180px;margin:auto;background:white;min-height:620px;padding:0 52px 24px}
header{background:url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDYwIDI3MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIwLjgiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjZDVlNmZmIi8+PHN0b3Agb2Zmc2V0PSIuMzUiIHN0b3AtY29sb3I9IiM3NmJhZmYiLz48c3RvcCBvZmZzZXQ9Ii43IiBzdG9wLWNvbG9yPSIjNDc3OWZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjZDJmNGZmIi8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2cpIiBzdHJva2Utd2lkdGg9IjEuMTUiPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjQ0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE5NC4wIDExMC4wKSByb3RhdGUoLTExLjApIiBvcGFjaXR5PSIwLjUzIi8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNDUuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTk2LjggMTExLjUpIHJvdGF0ZSgtOC4wKSIgb3BhY2l0eT0iMC41NCIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjQ3LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE5OS41IDExMy4xKSByb3RhdGUoLTQuOSkiIG9wYWNpdHk9IjAuNTUiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI0OC41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMDIuMyAxMTQuNikgcm90YXRlKC0xLjkpIiBvcGFjaXR5PSIwLjU2Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNTAuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjA1LjEgMTE2LjEpIHJvdGF0ZSgxLjEpIiBvcGFjaXR5PSIwLjU3Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNTEuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjA3LjggMTE3LjYpIHJvdGF0ZSg0LjEpIiBvcGFjaXR5PSIwLjU4Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNTMuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjEwLjYgMTE5LjIpIHJvdGF0ZSg3LjIpIiBvcGFjaXR5PSIwLjU5Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNTQuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjEzLjQgMTIwLjcpIHJvdGF0ZSgxMC4yKSIgb3BhY2l0eT0iMC42MCIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjU2LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxNi4xIDEyMi4yKSByb3RhdGUoMTMuMikiIG9wYWNpdHk9IjAuNjEiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI1Ny41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTguOSAxMjMuOCkgcm90YXRlKDE2LjMpIiBvcGFjaXR5PSIwLjYzIi8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNTkuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjIxLjYgMTI1LjMpIHJvdGF0ZSgxOS4zKSIgb3BhY2l0eT0iMC42NCIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjYwLjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIyNC40IDEyNi44KSByb3RhdGUoMjIuMykiIG9wYWNpdHk9IjAuNjUiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI2Mi4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMjcuMiAxMjguNCkgcm90YXRlKDI1LjQpIiBvcGFjaXR5PSIwLjY2Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNjMuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI5LjkgMTI5LjkpIHJvdGF0ZSgyOC40KSIgb3BhY2l0eT0iMC42NyIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjY1LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzMi43IDEzMS40KSByb3RhdGUoMzEuNCkiIG9wYWNpdHk9IjAuNjgiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI2Ni41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzUuNSAxMzIuOSkgcm90YXRlKDM0LjQpIiBvcGFjaXR5PSIwLjY5Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNjguMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM4LjIgMTM0LjUpIHJvdGF0ZSgzNy41KSIgb3BhY2l0eT0iMC43MCIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjY5LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0MS4wIDEzNi4wKSByb3RhdGUoNDAuNSkiIG9wYWNpdHk9IjAuNzEiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI3MS4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDMuOCAxMzcuNSkgcm90YXRlKDQzLjUpIiBvcGFjaXR5PSIwLjcyIi8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNzIuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ2LjUgMTM5LjEpIHJvdGF0ZSg0Ni42KSIgb3BhY2l0eT0iMC43MyIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9Ijc0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0OS4zIDE0MC42KSByb3RhdGUoNDkuNikiIG9wYWNpdHk9IjAuNzQiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI3NS41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTIuMSAxNDIuMSkgcm90YXRlKDUyLjYpIiBvcGFjaXR5PSIwLjc1Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iNzcuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjU0LjggMTQzLjYpIHJvdGF0ZSg1NS42KSIgb3BhY2l0eT0iMC43NiIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9Ijc4LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1Ny42IDE0NS4yKSByb3RhdGUoNTguNykiIG9wYWNpdHk9IjAuNzciLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI4MC4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjAuNCAxNDYuNykgcm90YXRlKDYxLjcpIiBvcGFjaXR5PSIwLjc4Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iODEuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjYzLjEgMTQ4LjIpIHJvdGF0ZSg2NC43KSIgb3BhY2l0eT0iMC43OSIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjgzLjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2NS45IDE0OS44KSByb3RhdGUoNjcuOCkiIG9wYWNpdHk9IjAuODEiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI4NC41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjguNiAxNTEuMykgcm90YXRlKDcwLjgpIiBvcGFjaXR5PSIwLjgyIi8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iODYuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjcxLjQgMTUyLjgpIHJvdGF0ZSg3My44KSIgb3BhY2l0eT0iMC44MyIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9Ijg3LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI3NC4yIDE1NC40KSByb3RhdGUoNzYuOSkiIG9wYWNpdHk9IjAuODQiLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI4OS4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNzYuOSAxNTUuOSkgcm90YXRlKDc5LjkpIiBvcGFjaXR5PSIwLjg1Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iOTAuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjc5LjcgMTU3LjQpIHJvdGF0ZSg4Mi45KSIgb3BhY2l0eT0iMC44NiIvPjxlbGxpcHNlIHJ4PSIxNDUuMyIgcnk9IjkyLjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI4Mi41IDE1OC45KSByb3RhdGUoODUuOSkiIG9wYWNpdHk9IjAuODciLz48ZWxsaXBzZSByeD0iMTQ1LjMiIHJ5PSI5My41IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyODUuMiAxNjAuNSkgcm90YXRlKDg5LjApIiBvcGFjaXR5PSIwLjg4Ii8+PGVsbGlwc2Ugcng9IjE0NS4zIiByeT0iOTUuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjg4LjAgMTYyLjApIHJvdGF0ZSg5Mi4wKSIgb3BhY2l0eT0iMC44OSIvPjwvZz48L3N2Zz4=) right -3% center / auto 124% no-repeat,radial-gradient(ellipse at 84% 110%,#204eb8,transparent 47%),linear-gradient(116deg,#101217,#141e30 60%,#112955);color:#fff;margin:0 -52px;padding:30px 52px 36px;min-height:218px}
header div,.barra,.nums,footer{display:flex;align-items:center;justify-content:space-between;gap:12px}
header div{font-size:13px;letter-spacing:.19em;font-weight:bold}
header span:last-child{font-size:12px;letter-spacing:.12em;border-radius:4px;padding:7px 14px;background:#345ee5}
h1{font-size:clamp(32px,4.2vw,49px);letter-spacing:-.046em;max-width:65%;font-weight:600;line-height:1.06;margin:28px 0 0;text-wrap:balance}
.nums{margin:0;padding:23px 0;border-bottom:1px solid #dce0e6}
.nums>div{flex:1;text-align:center;border-left:1px solid #dde1e6}
.nums>div:first-child{border:0}
.nums b{display:block;letter-spacing:-.04em;font-weight:600;font-size:30px;line-height:1.2}
small{color:#535966;font-size:15px;display:block;margin:0 0 3px}
.barra{margin:23px 0 14px}.barra strong{font-size:21px;letter-spacing:-.025em}
input{padding:10px 15px;font:inherit;background:#f4f5f7;max-width:48%;border:1px solid #e3e6eb;border-radius:5px;color:#171a20}
input:focus-visible,summary:focus-visible{outline:3px solid #345ee5}
.roll{overflow:auto}table{border-collapse:collapse;width:100%;white-space:nowrap;text-align:left;font-variant-numeric:tabular-nums}
td,th{padding:13px 16px;border-bottom:1px solid #e3e6ea}
th{background:#f3f5f8;color:#4b5463;font-size:14px;font-weight:600}
td:first-child{font-weight:600}
td:last-child{color:#254fc2;font-weight:600}
tr:hover td{background:#f5f8ff}
details{margin-top:25px;background:#f0f5ff;border-left:4px solid #345ee5;padding:16px 22px;border-radius:4px}
summary{cursor:pointer;font-size:18px;font-weight:600;letter-spacing:-.01em}p{margin:8px 0 0;color:#343d4c}
footer{font-size:14px;color:#606a79;margin-top:20px}
@media(max-width:820px){main{padding:0 18px 18px}header{margin:0 -18px;padding:18px;min-height:185px;background-size:auto 90%,auto,auto;background-position:right -105px bottom,center,center}header div{font-size:11px}h1{font-size:30px;max-width:68%;text-shadow:0 1px 5px #000}.nums b{font-size:20px;overflow-wrap:anywhere}small{font-size:13px}td{font-size:15px}.nums{gap:4px}.nums>div{padding:0 4px}header span:last-child{font-size:10px}}
@media(max-width:520px){header{background-image:linear-gradient(110deg,#0c1422,#224c9c);background-size:cover;background-position:center}h1{max-width:100%}header div{letter-spacing:.06em}.nums b{font-size:18px}.barra strong{font-size:17px}}
</style>"""
    pagina += f"""<title>{h(titulo)}</title><main>
<header><div><span>BRUNO NUNES &nbsp; / &nbsp; LAB 0{numero}</span><span>{h(area)}</span></div>
<h1>{h(titulo)}</h1></header><section class="nums">{cards}</section>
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
