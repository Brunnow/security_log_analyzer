from collections import Counter
from analyzer import analisar_logs

eventos, ips = analisar_logs()

print('===== RELATÓRIO DE SEGURANÇA =====')

eventos_contagem = Counter(eventos)
for evento, total in eventos_contagem.items():
    print(f'{evento}: {total} ocorrências')

ips_contagem = Counter(ips)
print('\nIPs com múltiplas tentativas:')
for ip, total in ips_contagem.items():
    if total > 1:
        print(f'{ip}: {total} tentativas')

print('\nRelatório finalizado.')
