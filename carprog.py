# -*- coding: utf-8 -*-
import os
import platform
from playsound import playsound

def beep():
    try:
        if platform.system() == "Windows":
            import winsound
            winsound.Beep(1000, 200)
        else:
            os.system('printf "\a"')
    except:
        pass


class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.speed = 0
        self.gear = 'N'
        self.running = True
        self.state = 'IDLE'
        self.alert_triggered = False
        self.race_mode_active = False

    def shift_gear(self, gear):
        if gear in ['1', '2', '3', '4', '5', '6', 'R', 'N']:
            self.gear = gear
            self.state = 'IDLE'

    def accel(self):
        self.state = 'ACCEL'
        if self.gear == 'R':
            self.speed = max(self.speed - 5, -30)
        elif self.gear != 'N':
            self.speed += int(self.gear) * 5
        self.speed = max(min(self.speed, 250), -30)

        if self.speed >= 120 and not self.alert_triggered:
            beep()
            self.alert_triggered = True
        if self.speed >= 180:
            beep()

        if self.speed >= 190 and not self.race_mode_active:
            self.race_mode_active = True
            print("RACE MODE ENGAGED")
            try:
                playsound('TokyoDrift.mp3', block=False)
            except:
                pass
        elif self.speed < 190:
            self.race_mode_active = False

    def brake(self):
        self.state = 'BRAKE'
        if self.speed > 0:
            self.speed -= 10
        elif self.speed < 0:
            self.speed += 10
        if abs(self.speed) < 5:
            self.speed = 0
        if self.speed < 120:
            self.alert_triggered = False
        if self.speed < 190:
            self.race_mode_active = False

    def stop(self):
        self.running = False

    def dashboard(self):
        os.system('cls' if os.name == 'nt' else 'clear')

        bar_len = 20
        ratio = min(abs(self.speed) / 250, 1)
        filled = int(ratio * bar_len)
        bar = '=' * filled + '-' * (bar_len - filled)

        if self.state == 'ACCEL':
            action = "Accelerating"
        elif self.state == 'BRAKE':
            action = "Braking"
        else:
            action = "Idle"

        direction = "Reverse" if self.speed < 0 else "Forward"

        print("___________________________________________")
        print(f"{self.make} {self.model}")
        print("___________________________________________")
        print(f"Gear: {self.gear} | {direction}")
        print(f"Speed: {abs(self.speed)} km/h")
        print(f"[{bar}]")
        print(f"Status: {action}")

        if self.speed >= 190:
            print("Race Mode Active")
        elif self.speed >= 180:
            print("Overspeed Warning")
        elif self.speed >= 120:
            print("Speed Limit Warning")
        else:
            print("Normal")

        print("===========================================")
        print("1–6: Gear | R: Reverse | N: Neutral")
        print("W: Accelerate | S: Brake | X: Exit")
        print("===========================================")


car = Car("Nissan", "GT-R")

while car.running:
    car.dashboard()
    cmd = input("Command: ").upper().strip()

    if cmd in ['1', '2', '3', '4', '5', '6', 'R', 'N']:
        car.shift_gear(cmd)
    elif cmd == 'W':
        car.accel()
    elif cmd == 'S':
        car.brake()
    elif cmd == 'X':
        car.stop()
    else:
        car.state = 'IDLE'