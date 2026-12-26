from lab import ler
l = ler('dns.pcap')
assert len(l)==3
assert [r[3] for r in l]==['18 ms','14 ms','20 ms']
assert l[1][2]=='NXDOMAIN' and l[1][-1]==0
assert l[0][1]==l[2][1] and l[0][1]!=l[1][1]
print("Testes concluídos sem divergências.")
