# embarcados

Pisca um LED conectado a um pino GPIO de uma Raspberry Pi e o executa como um serviço do sistema (`systemd`), iniciando automaticamente no boot.

## Como funciona

- O pino **GPIO 20** (numeração **BCM**) é configurado como saída.
- Em loop infinito, o pino fica em nível **alto por 5 s** e em nível **baixo por 5 s**, fazendo o LED piscar.
- Ao parar o serviço, um segundo script coloca o pino em nível baixo e libera os GPIOs (`GPIO.cleanup()`).

## Arquivos

| Arquivo | Função |
|---------|--------|
| `blenk.py` | Script principal. Configura o GPIO 20 como saída e alterna alto/baixo a cada 5 segundos. |
| `blenk_stop.py` | Script de parada. Coloca o GPIO 20 em nível baixo e chama `GPIO.cleanup()`. |
| `blenk_py.service` | Unidade `systemd` ("Blenk LED"). Usa `blenk.py` em `ExecStart` e `blenk_stop.py` em `ExecStop`, e é habilitada no boot via `multi-user.target`. |
| `.gitignore` | Arquivos ignorados pelo Git. |

## Requisitos

- Raspberry Pi com Raspberry Pi OS (ou outra distribuição com `systemd`)
- Python 3 com a biblioteca `RPi.GPIO`
- Um LED ligado ao **GPIO 20** (pino físico 38) e ao GND. Use um resistor em série (valor típico: 220 Ω a 330 Ω).

## Instalação e uso

### 1. Copiar os arquivos

O arquivo `blenk_py.service` espera os scripts em:

```
/home/sel/Documentos/Pratica5/
```

Se usar outro usuário ou outra pasta, ajuste os caminhos `ExecStart` e `ExecStop` e o campo de usuário no arquivo `.service`.

### 2. Tornar os scripts executáveis

```bash
chmod +x /home/sel/Documentos/Pratica5/blenk.py
chmod +x /home/sel/Documentos/Pratica5/blenk_stop.py
```

### 3. Testar manualmente

```bash
python3 blenk.py        # pisca o LED (Ctrl+C para interromper)
python3 blenk_stop.py   # apaga o LED e libera o GPIO
```

### 4. Instalar o serviço

```bash
sudo cp blenk_py.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable blenk_py.service   # inicia automaticamente no boot
sudo systemctl start blenk_py.service    # inicia agora
```

### 5. Gerenciar o serviço

```bash
sudo systemctl status blenk_py.service   # ver estado
sudo systemctl stop blenk_py.service     # parar (executa blenk_stop.py)
sudo systemctl disable blenk_py.service  # desativar no boot
```

## Observações

- Os scripts começam com `#!/usr/bin/env python3`, por isso precisam de permissão de execução para serem chamados diretamente pelo `systemd`.
- O arquivo `blenk_py.service` usa finais de linha do Windows (CRLF). Se o `systemd` reclamar ao carregar a unidade, converta para o formato Unix:
  ```bash
  sed -i 's/\r$//' blenk_py.service
  ```
- No arquivo `.service` o campo de usuário está escrito como `user=sel`. O `systemd` diferencia maiúsculas de minúsculas, então o nome correto da diretiva é `User=sel`. Com `user=` em minúsculas, o `systemd` pode ignorá-la e executar o serviço como `root`.

## Imagens

<img width="720" height="1280" alt="image" src="https://github.com/user-attachments/assets/a1f5ac5e-623a-4676-94ee-cdbbd6a4001f" />

<img width="1156" height="521" alt="image" src="https://github.com/user-attachments/assets/33683e84-f7e3-4854-8ecc-da6ee2bd0783" />


