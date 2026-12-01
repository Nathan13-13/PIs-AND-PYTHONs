from gpiozero import LED, DigitalInputDevice, Buzzer
from picamera2 import Picamera2
from time import sleep
from datetime import datetime
from tkinter import *
from PIL import Image, ImageTk
import os

laser = LED(18)
sensor = DigitalInputDevice(17)
buzzer = Buzzer(27)

red_led = LED(22)
green_led = LED(23)

folder = "/home/natecat/rsberrypies/captures"
os.makedirs(folder, exist_ok=True)

camera = None
picture_taken = False
photo_image = None

root = Tk()
root.title("Laser Security System")
root.attributes("-fullscreen", True)
root.configure(bg="black")

status = Label(
    root,
    text="SYSTEM SECURE",
    font=("Arial", 30, "bold"),
    fg="green",
    bg="black"
)
status.pack(pady=15)

image_label = Label(root, bg="black")
image_label.pack(expand=True)

def display_picture(filename):
    global photo_image

    img = Image.open(filename)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight() - 100

    img.thumbnail((screen_width, screen_height))

    photo_image = ImageTk.PhotoImage(img)

    image_label.config(image=photo_image)
