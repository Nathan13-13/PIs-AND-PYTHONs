# Laser Security System

## About the Project
The **Laser Security System** is a Raspberry Pi security device that detects when a laser tripwire is crossed, it triggers visual and audio alarms, and immediately displays a photo of the intruder on a full screen monitor. Traditional alarms only make noise without showing who triggered them, while commercial smart cameras require Wi-Fi and monthly subscriptions. This project solves that problem by running completely offline using a laser beam, a digital light sensor, status LEDs, a buzzer, a Raspberry Pi Camera, and a custom Python Tkinter interface.

---

## List of Materials
* Raspberry Pi 4(running Raspberry Pi OS)
* Breadboard and Jumper Wires
* 5V Laser Transmitter Module
* Digital Light / Laser Receiver Sensor (`DigitalInputDevice`)
* Active Buzzer
* 1x Red LED and 1x Green LED (with current-limiting resistors)
* Raspberry Pi Camera Module (`Picamera2`)
* HDMI Display / Monitor

---

## How to Wire It
<img width="2592" height="1944" alt="image 000000" src="https://github.com/user-attachments/assets/fc589f71-1e87-43f4-93a0-19f572205f92" />
<img width="2592" height="1944" alt="image 000000(1)" src="https://github.com/user-attachments/assets/ba796bdd-0c68-4974-9afe-fbb4a87f47dc" />


* **Laser Transmitter:** Connect Signal (`S`) to **GPIO 18**, `VCC` to **5V**, and `GND` to **Ground**.
* **Digital Light Sensor:** Align directly across from the laser beam. Connect Signal (`OUT`) to **GPIO 17**, `VCC` to **3.3V**, and `GND` to **Ground**.
* **Active Buzzer:** Connect positive (`+`) to **GPIO 27** and negative (`-`) to **Ground**.
* **Red Status LED:** Connect anode (`+`) through a resistor to **GPIO 22** and cathode (`-`) to **Ground**.
* **Green Status LED:** Connect anode (`+`) through a resistor to **GPIO 23** and cathode (`-`) to **Ground**.
* **Camera & Screen:** Connect the Raspberry Pi Camera to the board's CSI camera port and connect the monitor via HDMI.

---

## How to Run Your Program
1. Open the **Terminal** on your Raspberry Pi.
2. Navigate to your project directory:
   ```bash
   cd /home/natecat/rsberrypies
   ```
3. Make sure the required Python libraries (`gpiozero`, `picamera2`, `Pillow`) are installed:
   ```bash
   sudo apt install python3-gpiozero python3-picamera2 python3-pil python3-pil.imagetk
   ```
4. Aim the laser on **GPIO 18** directly at the sensor on **GPIO 17**.
5. Run the Python script:
   ```bash
   python3 main.py
   ```
   *(Replace `main.py` with your exact `.py` filename if different.)*
6. The interface will launch in full screen showing **SYSTEM SECURE**. Press `Alt + F4` or `Ctrl + C` in the terminal to exit.

---

## What the Code Does
This program combines hardware control (`gpiozero`), camera capture (`picamera2`), image processing (`PIL`), and a graphical user interface (`tkinter`):

```python
from gpiozero import LED, DigitalInputDevice, Buzzer
from picamera2 import Picamera2
from time import sleep
from datetime import datetime
from tkinter import *
from PIL import Image, ImageTk
import os

# Initialize hardware pins for the laser, light sensor, buzzer, and status LEDs
laser = LED(18)
sensor = DigitalInputDevice(17)
buzzer = Buzzer(27)

red_led = LED(22)
green_led = LED(23)

# Automatically create the directory where intruder photos are saved
folder = "/home/natecat/rsberrypies/captures"
os.makedirs(folder, exist_ok=True)

# Track camera state and prevent duplicate photos during a single tripwire trigger
camera = None
picture_taken = False
photo_image = None

# Set up a full screen black Tkinter window as the security control panel
root = Tk()
root.title("Laser Security System")
root.attributes("-fullscreen", True)
root.configure(bg="black")

# Create the top status banner showing whether the system is secure or breached
status = Label(
    root,
    text="SYSTEM SECURE",
    font=("Arial", 30, "bold"),
    fg="green",
    bg="black"
)
status.pack(pady=15)

# Create an empty label area below the banner to display captured intruder photos
image_label = Label(root, bg="black")
image_label.pack(expand=True)

# Load a saved image, scale it to fit the screen without overlapping the banner, and display it
def display_picture(filename):
    global photo_image

    img = Image.open(filename)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight() - 100

    img.thumbnail((screen_width, screen_height))

    photo_image = ImageTk.PhotoImage(img)

    image_label.config(image=photo_image)
```

---

## Resources
* [gpiozero Documentation](https://readthedocs.io)
* [Picamera2 Official Manual](https://raspberrypi.com)
* [Python Tkinter Documentation](https://python.org)
* [Pillow (PIL) ImageTk Module Guide](https://readthedocs.io)
