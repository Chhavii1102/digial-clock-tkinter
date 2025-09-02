import tkinter as tk
import time

def update():

    current_time=time.strftime("%I:%M:%S:%p")
    current_date=time.strftime("%A,%d %B %Y")
    
    time_label.config(text=current_time)
    date_label.config(text=current_date)
   
    root.after(1000,update)

    
root=tk.Tk()
root.geometry("600x400")
root.resizable(False,False)
root.title("Digital Clock")
root.config(bg="black")

#Title

title=tk.Label(root,font=("Calibri",40,"bold"),bg="black",fg="cyan",text="Digital Clock")
title.pack(pady=20)

#Timelabel

time_label=tk.Label(root,font=("Arial",50,"bold"),bg="black",fg="lime",bd=10,relief = 'sunken')
time_label.pack(pady=10)

#Datelabel

date_label=tk.Label(root,font=("Arial",30,"bold"),bg="black",fg="white")
date_label.pack(pady=10)

update()

root.mainloop()
