#!/usr/bin/env python3 #parte necessária para a rasp ler os arquivos .py

import RPi.GPIO as GPIO #importa a entrada/saida gpio
from time import sleep #importa a função sleep

GPIO.setmode(GPIO.BCM) # escolhe a forma no gpio
GPIO.setup(20, GPIO.OUT) #escolhe a o gpio 20 e coloca como saida

while True: # código que faz a saida ter saida alta e baixa piscando a cada 5 segundos
	GPIO.output(20, True)
	sleep(5)
	
	GPIO.output(20, False)
	sleep(5)
