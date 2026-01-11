from collections import Counter

def analisar_logs():
    eventos = []
    ips = []

    with open('logs.log', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            if 'LOGIN FAILED' in linha:
                eventos.append('LOGIN FAILED')
                if 'ip=' in linha:
                    ip = linha.split('ip=')[-1].strip()
                    ips.append(ip)

    return eventos, ips

if __name__ == "__main__":
    eventos, ips = analisar_logs()

    print('Eventos detectados:')
    print(Counter(eventos))

    print('\nIPs suspeitos:')
    print(Counter(ips))
