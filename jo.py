#يوسف رضا السيد رمضان
from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("400x400")   

#  Background 
canvas = Canvas(root, width=400, height=400)
canvas.pack(fill="both", expand=True)

#  colors
color1 = "#74ebd5"   
color2 = "#9face6"  

for i in range(400):
    r1 = int(int(color1[1:3],16)+ (int(color2[1:3], 16) - int(color1[1:3], 16)) * (i / 400))
    g1 = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * (i / 400))
    b1 = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * (i / 400))
    color = f"#{r1:02x}{g1:02x}{b1:02x}"
    canvas.create_line(0, i, 400, i, fill=color)

# Create a frame 
frame = Frame(canvas, bg="", highlightthickness=0)
canvas.create_window(200, 200, window=frame)
myyoussef = Button(frame, text="youssef")
myyoussef.pack(pady=10)
myevent= ttk.Button(frame, text="event")
myevent.pack(pady=10)
mybutton4 = Radiobutton(frame, text="option 2")
mybutton4.pack(pady=10)
mybutton5 = ttk.Radiobutton(frame, text="option 2")
mybutton5.pack(pady=10)

root.mainloop()
