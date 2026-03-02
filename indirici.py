import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import messagebox
import yt_dlp
import threading
import os
import shutil 

class WebTarziIndirici:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Dönüştürücü")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Klasör Ayarları
        self.desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        self.temp_path = os.path.join(os.getcwd(), "temp_downloads") 
        
        # Temp klasörü yoksa oluştur
        if not os.path.exists(self.temp_path):
            os.makedirs(self.temp_path)

        self.indirilen_dosya_adi = None 

        # --- TASARIM ---
        main_frame = ttk.Frame(root, padding=30)
        main_frame.pack(expand=True, fill=BOTH)

        # Başlık
        ttk.Label(main_frame, text="Video & MP3 Dönüştürücü", font=("Helvetica", 20, "bold"), bootstyle="primary").pack(pady=(0, 5))
        ttk.Label(main_frame, text="Videoyu hazırlamak için linki yapıştırın", font=("Helvetica", 10), bootstyle="secondary").pack(pady=(0, 20))

        # URL Giriş
        self.url_var = tk.StringVar()
        self.url_entry = ttk.Entry(main_frame, textvariable=self.url_var, font=("Helvetica", 12), bootstyle="default")
        self.url_entry.pack(fill=X, ipady=10, pady=10)

        # Format Seçimi
        format_frame = ttk.Frame(main_frame)
        format_frame.pack(pady=10)
        self.format_var = tk.StringVar(value="mp4")
        ttk.Radiobutton(format_frame, text="MP4 (Video)", variable=self.format_var, value="mp4", bootstyle="info-toolbutton").pack(side=LEFT, padx=10)
        ttk.Radiobutton(format_frame, text="MP3 (Ses)", variable=self.format_var, value="mp3", bootstyle="info-toolbutton").pack(side=LEFT, padx=10)

        # --- YÜKLEME EKRANI ---
        self.status_frame = ttk.Frame(main_frame)
        self.status_frame.pack(fill=X, pady=20)
        
        self.lbl_yuzde = ttk.Label(self.status_frame, text="Hazır", font=("Helvetica", 12, "bold"), anchor="center")
        self.lbl_yuzde.pack()
        self.gauge = ttk.Floodgauge(
            self.status_frame, 
            bootstyle="primary", 
            font=("Helvetica", 10), 
            mask="İşleniyor... {}%", 
            maximum=100, 
            value=0
        )
        self.gauge.pack(fill=X, ipady=8, pady=5)

        # --- BUTONLAR ALANI ---
        self.btn_area = ttk.Frame(main_frame)
        self.btn_area.pack(pady=20, fill=X)

        # 1. Aşama Butonu: HAZIRLA
        self.btn_hazirla = ttk.Button(
            self.btn_area, 
            text="DÖNÜŞTÜRMEYİ BAŞLAT", 
            command=self.baslat_hazirlik, 
            bootstyle="primary", 
            width=25
        )
        self.btn_hazirla.pack(ipady=10, fill=X)

        # 2. Aşama Butonu: İNDİR (Başlangıçta GİZLİ)
        self.btn_indir = ttk.Button(
            self.btn_area, 
            text="📥 DOSYAYI BİLGİSAYARA İNDİR", 
            command=self.dosyayi_teslim_et, 
            bootstyle="success", 
            width=25,
            state=DISABLED 
        )

    def baslat_hazirlik(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showwarning("Hata", "Link girmeyi unuttunuz.")
            return

        self.btn_hazirla.config(state=DISABLED, text="Lütfen Bekleyin...")
        self.gauge.configure(value=0, bootstyle="primary")
        self.lbl_yuzde.config(text="Veriler alınıyor...", bootstyle="primary")
        
        threading.Thread(target=self.arkaplan_indirme, args=(url,), daemon=True).start()

    def arkaplan_indirme(self, url):
        import sys
        if hasattr(sys, '_MEIPASS'):
            ffmpeg_path = os.path.join(sys._MEIPASS, 'ffmpeg.exe')
        else:
            ffmpeg_path = 'ffmpeg'

        ydl_opts = {
            'outtmpl': os.path.join(self.temp_path, '%(title)s.%(ext)s'),
            'noplaylist': True,
            'progress_hooks': [self.progress_hook],
            'ffmpeg_location': ffmpeg_path,
        }

        format_tipi = self.format_var.get()
        if format_tipi == "mp3":
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
        else:
            ydl_opts.update({'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4'})

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                if format_tipi == 'mp3':
                    filename = os.path.splitext(filename)[0] + ".mp3"
                
                self.indirilen_dosya_adi = filename

            self.root.after(0, self.hazirlik_tamamlandi)

        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Hata", str(e)))
            self.root.after(0, self.reset_ui)

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            try:
                p = d.get('_percent_str', '0%').replace('%','')
                val = float(p)
                self.gauge.configure(value=val)
                self.lbl_yuzde.config(text=f"Dönüştürülüyor... %{val:.1f}")
                self.root.update_idletasks()
            except: pass

    def hazirlik_tamamlandi(self):
        self.gauge.configure(value=100, bootstyle="success")
        self.lbl_yuzde.config(text="HAZIR! İndirebilirsiniz.", bootstyle="success")
        
        self.btn_hazirla.pack_forget() 
        self.btn_indir.pack(ipady=10, fill=X) 
        self.btn_indir.config(state=NORMAL) 

    def dosyayi_teslim_et(self):
        if self.indirilen_dosya_adi and os.path.exists(self.indirilen_dosya_adi):
            try:
                dosya_ismi = os.path.basename(self.indirilen_dosya_adi)
                hedef = os.path.join(self.desktop_path, dosya_ismi)
                
                shutil.move(self.indirilen_dosya_adi, hedef)
                
                messagebox.showinfo("Başarılı", f"Dosya başarıyla Masaüstüne indi!\n\nDosya: {dosya_ismi}")
                self.reset_ui()
            except Exception as e:
                messagebox.showerror("Hata", f"Dosya taşınırken hata: {e}")
        else:
            messagebox.showerror("Hata", "Dosya bulunamadı.")

    def reset_ui(self):
        self.btn_indir.pack_forget()
        self.btn_hazirla.pack(ipady=10, fill=X)
        self.btn_hazirla.config(state=NORMAL, text="DÖNÜŞTÜRMEYİ BAŞLAT")
        self.gauge.configure(value=0, bootstyle="primary")
        self.lbl_yuzde.config(text="Hazır", bootstyle="primary")
        self.url_var.set("")

if __name__ == "__main__":
    root = ttk.Window(themename="journal") 
    app = WebTarziIndirici(root)
    root.mainloop()