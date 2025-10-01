import customtkinter as ctk
import pyautogui 
import random
import keyboard

class AutoMouse:
    def __init__(self, root):
        self.root = root
        self.root.resizable(False,False)
        self.root.title("AutoMouse")
        self.root.geometry("200x200")
        self.root.configure(bg="#4E4C68")

        keyboard.add_hotkey("esc", self.switch)

        self.running = False
        self.w, self.h = pyautogui.size()

        ctk.CTkLabel(root, text="AutoMouse", font=("Arial", 20, "bold")).pack()
        ctk.CTkButton(root, text="start/\nfinish", command=self.switch, width=150, height=120).pack(expand=True)
        

    def switch(self):
        self.running = not self.running
        if self.running:
            self.move_mouse()
    
    def move_mouse(self):
        if self.running:
            x, y = pyautogui.position()
            pyautogui.moveTo(max(0, min(self.w-1, x + random.randint(-20, 20))),
                             max(0,min(self.h-1,y + random.randint(-20,20))), duration=0.5)
            self.root.after(100, self.move_mouse)

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    app = AutoMouse(root)
    root.mainloop()
