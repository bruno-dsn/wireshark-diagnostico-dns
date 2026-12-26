"""Gera apenas um arquivo. Nenhum pacote é enviado."""
from socket import inet_aton
import dpkt

def montar(mensagem, porta, volta):
    origem, destino = inet_aton('192.0.2.15'), inet_aton('192.0.2.53')
    a,b = bytes.fromhex('020000000001'),bytes.fromhex('020000000002')
    s,d = porta,53
    if volta:
        origem,destino,a,b,s,d = destino,origem,b,a,d,s
    udp = dpkt.udp.UDP(sport=s,dport=d,data=bytes(mensagem))
    udp.ulen = len(udp)
    ip = dpkt.ip.IP(src=origem,dst=destino,p=17,data=udp)
    return bytes(dpkt.ethernet.Ethernet(src=a,dst=b,type=0x0800,data=ip))

with open('dns.pcap','wb') as arq:
    pcap = dpkt.pcap.Writer(arq)
    for i,(nome,codigo,ms) in enumerate([
            ('portal.example',0,18),('portla.example',3,14),('portal.example',0,20)],1):
        pergunta = dpkt.dns.DNS.Q(name=nome,type=1)
        req = dpkt.dns.DNS(id=i,qd=[pergunta])
        resp = dpkt.dns.DNS(id=i,qd=[pergunta],qr=1,ra=1,rcode=codigo)
        if codigo == 0:
            resp.an = [dpkt.dns.DNS.RR(name=nome,type=1,ttl=60,rdata=inet_aton('192.0.2.80'))]
        t = 1797768000+i-1
        pcap.writepkt(montar(req,51000+i,False),t)
        pcap.writepkt(montar(resp,51000+i,True),t+ms/1000)
