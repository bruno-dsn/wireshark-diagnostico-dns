# Wireshark • Erro de DNS ou rede lenta?

Um portal parece falhar na segunda tentativa. Para entender o motivo, preparei um PCAP pequeno com três consultas DNS e três respostas. Ele foi gerado offline em Python. A imagem mostra a leitura do arquivo pelo meu programa. Abaixo está o roteiro para conferir os pacotes no Wireshark.

![Resultado do laboratório 4 em Python](resultado.png)

## Como praticar

Baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra um terminal dentro dela. Use Python 3.10 ou mais recente. No Windows, se necessário, troque `python` por `py`. No Linux ou macOS, use `python3`.

```bash
python -m pip install -r requirements.txt
python lab.py
python testes.py
```

O primeiro comando de execução imprime a análise e atualiza [resultado.html](resultado.html). Abra o arquivo salvo no navegador, filtre a tabela e clique na pergunta para conferir a explicação. O segundo verifica a amostra original. Para começar sem instalar nada, abra diretamente o HTML baixado.

## Roteiro no Wireshark

O arquivo [dns.pcap](dns.pcap) já está pronto. Para a leitura visual, basta abrir **File → Open** no Wireshark e escolher o arquivo baixado. O pacote Python `dpkt` só é usado para o leitor e o gerador.

1. No campo de filtro de exibição, digite `dns`. Devem aparecer seis quadros, entre o cliente `192.0.2.15` e o resolvedor `192.0.2.53`. São endereços reservados para exemplos.
2. Use `dns.flags.response == 1` para manter as respostas. Selecione o quadro 2 e expanda **Domain Name System**. Confira a pergunta, o identificador da transação e o conteúdo da resposta.
3. Aplique `dns.flags.rcode == 3`. Sobrou o quadro 4. O código 3 significa NXDOMAIN, isto é, o nome consultado não existe na visão desse resolvedor.
4. Remova o filtro e compare os campos `dns.qry.name` dos quadros 1, 3 e 5. Leia as letras do nome. Selecione cada resposta e veja o tempo desde o pedido em `dns.time` quando disponível.
5. Para produzir sua própria evidência, capture a lista completa e depois a resposta 4 com a consulta e o código expandidos. Use apenas o PCAP didático.

| Quadros | Consulta A | Resultado | Tempo |
|---|---|---|---|
| 1 e 2 | `portal.example` | NOERROR, um registro A | 18 ms |
| 3 e 4 | `portla.example` | NXDOMAIN, sem resposta A | 14 ms |
| 5 e 6 | `portal.example` | NOERROR, um registro A | 20 ms |

## O diagnóstico

A ordem de duas letras mudou. O resolvedor respondeu inclusive à consulta incorreta. Minha primeira ação seria confirmar a grafia do endereço ou do favorito usado. Não há tráfego HTTP no arquivo, então o funcionamento do portal ainda precisaria ser validado.

[gerar.py](gerar.py) cria a amostra localmente com horários definidos. [lab.py](lab.py) associa os pares pelos IDs únicos deste arquivo. Em uma captura real eu também conferiria os endereços, portas, sentido e possíveis retransmissões.

## Agora mude uma coisa

Em uma cópia de `gerar.py`, substitua a duração de 14 por 140. Rode `python gerar.py` e `python lab.py`. Agora a resposta negativa é a mais lenta, mas o motivo indicado pelo DNS continua o mesmo. O título do painel descreve o cenário original. Restaure a amostra antes de rodar os testes.

## O que aprendi com o exemplo

Tempo de resposta e resultado da consulta respondem a perguntas diferentes. Consigo demonstrar isso em seis quadros sem gravar o tráfego de outras pessoas.

### Para conferir

[Wireshark • Campos DNS](https://www.wireshark.org/docs/dfref/d/dns.html) · [Filtros de exibição](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html)

[Voltar ao portfólio de Bruno Nunes](https://github.com/bruno-dsn)

