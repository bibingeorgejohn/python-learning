#!/usr/bin/env python3

# Import necessary libraries
import tkinter as tk
from tkinter import messagebox

# Define the main application window class
class HelloWorldGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hello World GUI")
        self.root.geometry("300x200")

        # Create a label
        self.label = tk.Label(root, text="Hello, World!")
        self.label.pack(pady=20)

        # Create a button
        self.button = tk.Button(root, text="Click Me", command=self.on_button_click)
        self.button.pack(pady=10)

    def on_button_click(self):
        # Show a message box when the button is clicked
        messagebox.showinfo("Message", "Hello, World!")

# Create the main window and run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = HelloWorldGUI(root)
    root.mainloop()