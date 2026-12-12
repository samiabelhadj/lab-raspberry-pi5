from flask import Flask, jsonify
import socket

app = Flask(__name__)


def temperature_cpu():
    with open("/sys/class/thermal/thermal_zone0/temp") as f:
        return int(f.read()) / 1000


@app.get("/")
def accueil():
    return "Bonjour depuis mon Raspberry Pi 5 !"


@app.get("/sante")
def sante():
    return jsonify(hote=socket.gethostname(),
                   temperature_cpu=temperature_cpu())
