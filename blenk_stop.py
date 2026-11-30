#!/usr/bin/env python3 

# faz o mesmo que o blenk.py mas só coloca a saida baixa
import RPi.GPIO as GPIO

GPIO.setwarnings(False) 
GPIO.setmode(GPIO.BCM)

GPIO.setup(20, GPIO.OUT)
GPIO.output(20, False) # saida em valor baixo

GPIO.cleanup() # libera a saida
