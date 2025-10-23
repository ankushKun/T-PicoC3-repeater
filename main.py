"""
ESP32-C3 NAT Router Status Display
Shows static WiFi network information on TFT display
"""

import utime
from machine import Pin
import st7789
import tft_config
import vga1_8x16 as font

# --- Display init ---
tft = tft_config.config(3)
tft.init()

# --- Configuration ---
SSID = "NINTENDO_WIFI"
IP = "192.168.4.1"

def draw_status():
    """Draw the router status display"""
    tft.fill(st7789.BLACK)
    
    y = 10
    line_spacing = 15
    
    # Title
    tft.text(font, "Wifi Repeater", 10, y, st7789.CYAN)
    y += line_spacing
    
    # Horizontal line
    for x in range(10, 230):
        tft.pixel(x, y, st7789.CYAN)
    y += 10
    
    # SSID (aligned)
    tft.text(font, "SSID     :", 10, y, st7789.YELLOW)
    tft.text(font, SSID, 95, y, st7789.WHITE)
    y += line_spacing
    
    # IP Address (aligned)
    tft.text(font, "IP       :", 10, y, st7789.YELLOW)
    tft.text(font, IP, 95, y, st7789.WHITE)
    y += line_spacing
    
    # Internet status (aligned)
#     tft.text(font, "Internet :", 10, y, st7789.YELLOW)
#     tft.text(font, "?", 95, y, st7789.MAGENTA)
#     y += line_spacing
    
    # Connected clients (aligned)
#     tft.text(font, "Clients  :", 10, y, st7789.YELLOW)
#     tft.text(font, "?", 95, y, st7789.MAGENTA)

# Initial draw
draw_status()

# Keep display alive
while True:
    utime.sleep(1)


