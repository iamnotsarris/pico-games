import machine # biblioteca de controle de microcontrolador
import time # biblioteca para o controle de temporização
ld = machine.Pin('LED', machine.Pin.OUT) # configuração do pino do LED
while True:
    led.value(True) # liga o LED
    time.sleep(1) # espera um segundo
    led.value(False) # desliga o LED
    time.sleep(1) # espera um segundo