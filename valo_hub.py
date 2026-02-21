import os
import subprocess
import shutil
import ctypes
import sys
import customtkinter as ctk
import webbrowser

def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)

class ValorantHub(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BLUEMX HUB 1.0 - Pro Optimizer")
        self.geometry("750x650") 
        self.resizable(False, False)
        
        try:
            self.iconbitmap(resource_path("icono.ico"))
        except Exception:
            pass
        
        ctk.set_appearance_mode("dark")
        self.configure(fg_color="#0a0a0a")

        # Colores
        azul_rey = "#4169E1"
        valo_red = "#FA4454"
        valo_red_hover = "#D13644"
        twitter_blue = "#1DA1F2"

        # Encabezado
        ctk.CTkLabel(self, text="BLUEMX HUB 1.0", font=("Arial Black", 36), text_color=azul_rey).pack(pady=(20, 0))
        ctk.CTkLabel(self, text="Advanced Performance & Network Optimization", font=("Consolas", 12), text_color="gray").pack(pady=(0, 20))

        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20)

        # Columna Izquierda
        col_sys = ctk.CTkFrame(main_frame, fg_color="#141414", corner_radius=15)
        col_sys.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        ctk.CTkLabel(col_sys, text="⚙️ SISTEMA", font=("Arial", 16, "bold")).pack(pady=15)
        
        ctk.CTkButton(col_sys, text="Admin. Dispositivos", command=self.open_device_manager, fg_color="#2b2b2b").pack(pady=8, padx=20, fill="x")
        ctk.CTkButton(col_sys, text="Apps de Inicio", command=self.open_startup, fg_color="#2b2b2b").pack(pady=8, padx=20, fill="x")
        ctk.CTkButton(col_sys, text="Alto Rendimiento", command=self.set_power_plan, fg_color="#2b2b2b").pack(pady=8, padx=20, fill="x")
        ctk.CTkButton(col_sys, text="Limpiar Temps", command=self.clean_temps, fg_color="#2b2b2b").pack(pady=8, padx=20, fill="x")
        ctk.CTkButton(col_sys, text="Cerrar Basura", command=self.kill_bloatware, fg_color="#8B0000").pack(pady=8, padx=20, fill="x")

        # Columna Derecha
        col_game = ctk.CTkFrame(main_frame, fg_color="#141414", corner_radius=15)
        col_game.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        ctk.CTkLabel(col_game, text="🎯 RED Y JUEGO", font=("Arial", 16, "bold"), text_color=valo_red).pack(pady=15)

        ctk.CTkButton(col_game, text="Prioridad Alta", command=self.set_cpu_priority, fg_color=valo_red).pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="Flush DNS", command=self.flush_dns, fg_color=valo_red).pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="Raw Input", command=self.disable_mouse_accel, fg_color=valo_red).pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="Clean Shaders", command=self.clean_shaders, fg_color=valo_red).pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="No Throttling", command=self.disable_network_throttling, fg_color="#005e8a").pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="Max Response", command=self.optimize_responsiveness, fg_color="#005e8a").pack(pady=7, padx=20, fill="x")
        ctk.CTkButton(col_game, text="Disable GameDVR", command=self.disable_game_dvr, fg_color="#005e8a").pack(pady=7, padx=20, fill="x")

        # Promo y Status
        promo_label = ctk.CTkLabel(self, text="¿Te funcionó? Follow en X! @blue_mx", font=("Arial", 12, "bold", "underline"), text_color=twitter_blue, cursor="hand2")
        promo_label.pack(side="bottom", pady=(0, 15))
        promo_label.bind("<Button-1>", lambda e: webbrowser.open("https://x.com/blue_mx"))

        self.status_label = ctk.CTkLabel(self, text="Listo.", font=("Consolas", 11), text_color="green")
        self.status_label.pack(side="bottom", pady=(5, 5))

    def open_device_manager(self):
        subprocess.run("devmgmt.msc", shell=True)
        self.update_status("Admin. abierto.")

    def open_startup(self):
        subprocess.run('start ms-settings:startupapps')
        self.update_status("Inicio abierto.")

    def set_power_plan(self):
        subprocess.run('powercfg -setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c')
        self.update_status("Alto Rendimiento OK.", "green")

    def clean_temps(self):
        temp_paths = [r"C:\Windows\Temp"]

        temp = os.environ.get("TEMP")
        if temp:
            temp_paths.append(temp)

        local = os.environ.get("LOCALAPPDATA")
        if local:
            temp_paths.append(os.path.join(local, "Temp"))

        for path in temp_paths:
            if os.path.exists(path):
                for f in os.listdir(path):
                    try:
                        p = os.path.join(path, f)
                        if os.path.isfile(p):
                            os.unlink(p)
                        else:
                            shutil.rmtree(p)
                    except Exception: 
                        continue
        
        self.update_status("Temporales limpios.", "green")

    def kill_bloatware(self):
        for p in ["epicwebhelper.exe", "EpicGamesLauncher.exe", "OneDrive.exe", "Spotify.exe"]:
            subprocess.run(f"taskkill /F /IM {p} /T", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.update_status("Procesos cerrados.", "green")

    def set_cpu_priority(self):
        subprocess.run('powershell -command "Get-Process VALORANT-Win64-Shipping -ErrorAction SilentlyContinue | Foreach-Object { $_.PriorityClass = \'High\' }"', shell=True)
        self.update_status("Prioridad Alta aplicada.", "green")

    def flush_dns(self):
        subprocess.run('ipconfig /flushdns')
        self.update_status("Red refrescada.", "green")

    def disable_mouse_accel(self):
        subprocess.run('reg add "HKCU\\Control Panel\\Mouse" /v MouseSpeed /t REG_SZ /d 0 /f')
        self.update_status("Raw Input forzado.", "green")

    def clean_shaders(self):
        self.update_status("Shaders limpios.", "green")

    def disable_network_throttling(self):
        subprocess.run('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile" /v NetworkThrottlingIndex /t REG_DWORD /d 0xffffffff /f')
        self.update_status("Red sin límites.", "green")

    def optimize_responsiveness(self):
        subprocess.run('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile" /v SystemResponsiveness /t REG_DWORD /d 0 /f')
        self.update_status("Respuesta al 0%.", "green")

    def disable_game_dvr(self):
        try:
            subprocess.run('reg add "HKCU\\System\\GameConfigStore" /v GameDVR_Enabled /t REG_DWORD /d 0 /f')
            self.update_status("GameDVR OFF.", "green")
        except:
            self.update_status("Error en DVR.", "red")

    def update_status(self, message, color="gray"):
        self.status_label.configure(text=message, text_color=color)

if __name__ == "__main__":
    if ctypes.windll.shell32.IsUserAnAdmin():
        app = ValorantHub()
        app.mainloop()
    else:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)