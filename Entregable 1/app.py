import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import matplotlib
import os
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def generate_bar_chart():
  stats = ['HP', 'Attack', 'Defense', 'Sp. Attack', 'Sp. Defense', 'Speed']
  baseStats = [95, 65, 65, 110, 130, 60] 
  colors = ['#FF9999', '#FFCC99', '#99CCFF', '#FFCCFF', '#99FF99', '#CC99FF']

  # Create the plot
  plt.figure(figsize=(10, 6))  # resize
  plt.barh(stats, baseStats, color=colors)
  plt.xlabel('Base Stat Value')
  plt.ylabel('Stat Category')
  plt.title('Sylveon Base Stats')
  plt.xlim(0, 150)  # Adjust the x limit
  plt.tight_layout()  # Adjust layout

  # Save image file
  image_path = 'bar_chart.png'
  plt.savefig(image_path, bbox_inches='tight')
  plt.close()

  # Display the plot
  img = Image.open(image_path)
  img = img.resize((800, 400), Image.ANTIALIAS)  # Resize to window
  img = ImageTk.PhotoImage(img)

  chart_window = tk.Toplevel(root)
  chart_window.title("Bar Chart")
  label = tk.Label(chart_window, image=img)
  label.image = img  # Keep a reference
  label.pack()

  # Delete the image file
  os.remove(image_path)

# Function for Button 1
def button1_action():
  messagebox.showinfo("Funcionalidad 1", "Aca habría algo!")

# Function for Button 2
def button2_action():
  messagebox.showinfo("Funcionalidad 2", "Aca habría otra cosa!")

# Function for Button 3
def button3_action():
  messagebox.showinfo("Funcionalidad 3", "Y acá algo más!")

# Function for Button 4
def button4_action():
  root.quit()

# Create the main window
root = tk.Tk()
root.title("App Prototipo")

root.geometry("250x280")

# Create buttons
button1 = tk.Button(root, text="Funcionalidad 1", command=button1_action)
button1.pack(pady=10)

button2 = tk.Button(root, text="Funcionalidad 2", command=button2_action)
button2.pack(pady=10)

button3 = tk.Button(root, text="Funcionalidad 3", command=button3_action)
button3.pack(pady=10)

# Button to generate the bar chart
chart_button = tk.Button(root, text="Gráfico", command=generate_bar_chart)
chart_button.pack(pady=20)

# Exit button
button4 = tk.Button(root, text="Salir", command=button4_action)
button4.pack(pady=10)

# Start the main event loop
root.mainloop()
