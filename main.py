import tkinter as tk
import time, math

R = 140
CX = CY = R
NUM_RADIUS =110

root = tk.Tk()
root.title("Analog Clock")
canvas = tk.Canvas(root, width=2*R, height=2*R, bg='white')
canvas.pack()

canvas.create_oval(CX-R, CY-R, CX+R, CY+R, outline='black', width=2)

for i in range(12):
    angle = math.radians(i * 30 - 90)
    x_start = CX + (NUM_RADIUS - 20) * math.cos(angle)
    y_start = CY + (NUM_RADIUS - 20) * math.sin(angle)
    x_end = CX + NUM_RADIUS * math.cos(angle)
    y_end = CY + NUM_RADIUS * math.sin(angle)
    canvas.create_line(x_start, y_start, x_end, y_end, fill='black', width=3)

def update_clock():
    canvas.delete('hands')
    t = time.localtime()
    sec = t.tm_sec
    minute = t.tm_min + sec / 60.0
    hour = (t.tm_hour % 12) + minute / 60.0

    sec_angle = math.radians(sec * 6 - 90)
    min_angle = math.radians(minute * 6 - 90)
    hour_angle = math.radians(hour * 30 - 90)

    sec_x = CX + (R - 20) * math.cos(sec_angle)
    sec_y = CY + (R - 20) * math.sin(sec_angle)
    canvas.create_line(CX, CY, sec_x, sec_y, fill='red', width=1, tags='hands')

    min_x = CX + (R - 40) * math.cos(min_angle)
    min_y = CY + (R - 40) * math.sin(min_angle)
    canvas.create_line(CX, CY, min_x, min_y, fill='black', width=3, tags='hands')

    hour_x = CX + (R - 70) * math.cos(hour_angle)
    hour_y = CY + (R - 70) * math.sin(hour_angle)
    canvas.create_line(CX, CY, hour_x, hour_y, fill='black', width=5, tags='hands')

    root.after(1000, update_clock)  
update_clock()
root.mainloop() 
