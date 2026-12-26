"""Leitor para a amostra DNS/UDP do projeto, com IDs únicos."""
import dpkt
from painel import mostrar

def ler(arquivo):
    pedidos = {}
    linhas = []
    with open(arquivo, 'rb') as f:
        pacotes = list(dpkt.pcap.Reader(f))
    for n,(hora, bruto) in enumerate(pacotes,1):
        d = dpkt.dns.DNS(dpkt.ethernet.Ethernet(bruto).data.data.data)
        if not d.qr:
            pedidos[d.id] = (n,hora)
            continue
        primeiro,t = pedidos.pop(d.id)
        nome = d.qd[0].name.rstrip('.')
        codigo = {0:'NOERROR',3:'NXDOMAIN'}.get(d.rcode,str(d.rcode))
        linhas.append([f'{primeiro} / {n}',nome,codigo,f'{(hora-t)*1000:.0f} ms',len(d.an)])
    return linhas

if __name__=='__main__':
    linhas=ler('dns.pcap')
    mostrar(4,'A resposta mais rápida foi a que falhou', 'DNS  /  PCAP',
            [('Pares',len(linhas)),('NXDOMAIN',sum(x[2]=='NXDOMAIN' for x in linhas)),
             ('Servidor DNS','192.0.2.53')],
            ['Quadros','Consulta A','Resposta','Tempo','Registros'],linhas,
            'O servidor ficou fora do ar?',
            'O resolvedor respondeu aos três pedidos. Compare portla com portal. A resposta negativa chegou em 14 ms. A captura não mostra o serviço web.')
