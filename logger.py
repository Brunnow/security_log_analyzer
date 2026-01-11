import logging
from logging import FileHandler, StreamHandler, Filter

class FiltroDadosSensiveis(Filter):
    def filter(self, record):
        palavras_sensiveis = ['cartão', 'senha']
        for palavra in palavras_sensiveis:
            if palavra in record.msg.lower():
                record.msg = 'TENTATIVA DE VAZAMENTO DE DADOS SENSÍVEIS'
        return True

file_handler = FileHandler('logs.log', 'a', encoding='utf-8')
file_handler.setLevel(logging.WARNING)
file_handler.addFilter(FiltroDadosSensiveis())

stream_handler = StreamHandler()

logging.basicConfig(
    level=logging.DEBUG,
    format='%(levelname)s | %(asctime)s | %(message)s',
    handlers=[file_handler, stream_handler]
)
for _ in range(5):
    logging.warning('LOGIN FAILED user=admin ip=10.0.0.5')


# Simulação de eventos
logging.info('Sistema iniciado')
logging.critical('senha do usuário exposta')
logging.warning('LOGIN FAILED user=admin ip=192.168.0.10')
logging.warning('LOGIN FAILED user=admin ip=192.168.0.10')
logging.critical('cartão 1234-5678-9012')
