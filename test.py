import RPi.GPIO as GPIO


GPIO.setmode(GPIO.BCM)

class OutputDevice:
    def __init__(self, pin):
        self.pin = pin
        print(f"Init GPIO {pin}")
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)

    def on(self):
        print(f"Turn ON GPIO {self.pin}")
        GPIO.output(self.pin, GPIO.HIGH)

    def off(self):
        print(f"Turn OFF GPIO {self.pin}")
        GPIO.output(self.pin, GPIO.LOW)


devices = {
    #10p
    "air1": OutputDevice(17),
    
    "light1": OutputDevice(27),
    
    "air2": OutputDevice(22),
    "light2": OutputDevice(23),
    
    "air3": OutputDevice(24),
    #3p
    "light3": OutputDevice(25),
    #6p
    "air4": OutputDevice(5),
    #gnd
    #10p
}








from flask import Flask, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app)


@app.route("/", methods=["POST"])
def control():
    data = request.json

    ons = data.get("ons", [])
    offs = data.get("offs", [])

    for d in ons:
        if d in devices:
            devices[d].on()

    for d in offs:
        if d in devices:
            devices[d].off()

    print(data)
    return "ok"


if __name__ == "__main__":
    print("GPIO REST API running on port 5000")
    app.run(host="0.0.0.0", port=5000)
