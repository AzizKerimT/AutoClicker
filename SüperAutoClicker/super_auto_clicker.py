import customtkinter as ctk
import threading
import time
import keyboard
import mouse   # pyautogui yerine çok hızlı

# ======================
# Auto Clicker Class
# ======================
class AutoClicker:
    def __init__(self):
        self.running = False
        self.button = "left"
        self.cps = 10
        self.keybind = "f6"
        self.thread = None
        self.click_times = []

    def start(self):
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self.click_loop, daemon=True)
            self.thread.start()

    def stop(self):
        self.running = False

    def click_loop(self):
        while self.running:
            mouse.click(self.button)   # hızlı click
            self.click_times.append(time.time())
            # Eski tıklamaları temizle (1 saniyeden eski olanları sil)
            self.click_times = [t for t in self.click_times if time.time() - t <= 1]
            time.sleep(1 / self.cps)

    def set_cps(self, value):
        self.cps = int(value)

    def toggle(self, event=None):
        if self.running:
            self.stop()
        else:
            self.start()

    def get_current_cps(self):
        # Şu anki saniyelik click hızını ölç
        self.click_times = [t for t in self.click_times if time.time() - t <= 1]
        return len(self.click_times)

clicker = AutoClicker()

# ======================
# GUI
# ======================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Süper Auto Clicker")
root.geometry("520x450")

# CPS Slider
cps_label = ctk.CTkLabel(root, text="CPS (Tıklama Hızı): 10")
cps_label.pack(pady=10)

def update_cps(value):
    clicker.set_cps(value)
    cps_label.configure(text=f"CPS (Tıklama Hızı): {int(float(value))}")

cps_slider = ctk.CTkSlider(root, from_=1, to=1000, number_of_steps=999, command=update_cps)
cps_slider.set(10)
cps_slider.pack(pady=5)

# Sol / Sağ Buton Seçimi
button_frame = ctk.CTkFrame(root)
button_frame.pack(pady=10)

def select_button(which):
    if which == "left":
        clicker.button = "left"
        left_btn.configure(fg_color="#2ECC71", text="SOL (Seçili)")
        right_btn.configure(fg_color="transparent", text="SAĞ")
    else:
        clicker.button = "right"
        right_btn.configure(fg_color="#2ECC71", text="SAĞ (Seçili)")
        left_btn.configure(fg_color="transparent", text="SOL")

left_btn = ctk.CTkButton(button_frame, text="SOL", command=lambda: select_button("left"))
left_btn.grid(row=0, column=0, padx=10)

right_btn = ctk.CTkButton(button_frame, text="SAĞ", command=lambda: select_button("right"))
right_btn.grid(row=0, column=1, padx=10)

# Tuş Atama
keybind_label = ctk.CTkLabel(root, text=f"Aktif Tuş: {clicker.keybind.upper()}")
keybind_label.pack(pady=5)

def change_keybind():
    keybind_label.configure(text="Yeni tuşa bas...")
    key = keyboard.read_event(suppress=True).name
    clicker.keybind = key
    keybind_label.configure(text=f"Aktif Tuş: {key.upper()}")
    keyboard.add_hotkey(clicker.keybind, clicker.toggle)

keybind_btn = ctk.CTkButton(root, text="Tuş Ataması Yap", command=change_keybind)
keybind_btn.pack(pady=5)

# Başlat / Durdur Butonu
def toggle_clicker():
    if clicker.running:
        clicker.stop()
        start_btn.configure(text="Başlat")
    else:
        clicker.start()
        start_btn.configure(text="Durdur")

start_btn = ctk.CTkButton(root, text="Başlat", command=toggle_clicker)
start_btn.pack(pady=10)

# CPS Test Alanı (gerçek zamanlı)
test_frame = ctk.CTkFrame(root, width=400, height=100)
test_frame.pack(pady=15)

test_label = ctk.CTkLabel(test_frame, text="Gerçek CPS: 0", font=("Arial", 16))
test_label.pack(pady=10)

def update_test():
    cps_now = clicker.get_current_cps()
    test_label.configure(text=f"Gerçek CPS: {cps_now}")
    root.after(200, update_test)  # her 0.2s'de bir güncelle

update_test()

# Varsayılan tuşu bağla
keyboard.add_hotkey(clicker.keybind, clicker.toggle)

root.mainloop()
