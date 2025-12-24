import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from yt_dlp import YoutubeDL
import os


class YouTubeDownloaderPro:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader Pro")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        
        # Variables
        self.download_folder = tk.StringVar(value="Aucun dossier sélectionné")
        self.youtube_link = tk.StringVar()
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Est Prêt")
        self.download_thread = None
        self.is_paused = False
        self.is_cancelled = False
        
        # Chemin vers FFmpeg local
        self.ffmpeg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ffmpeg.exe')
        
        # Créer l'interface
        self.create_widgets()
        
    def create_widgets(self):
        # Créer un dégradé de fond (rouge-orange vers bleu-violet)
        self.canvas = tk.Canvas(self.root, width=700, height=500, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        # Créer le dégradé
        self.create_gradient()
        
        # Frame principal
        main_frame = tk.Frame(self.canvas, bg='#2c1810')
        main_frame.place(x=0, y=0, width=700, height=500)
        
        # Titre
        title_label = tk.Label(
            main_frame,
            text="🎬 YouTube Downloader Pro",
            font=("Arial", 16, "bold"),
            bg='#2c1810',
            fg='white'
        )
        title_label.place(x=20, y=10)
        
        # Section Dossier
        folder_frame = tk.Frame(main_frame, bg='#4a2820', relief=tk.RAISED, bd=2)
        folder_frame.place(x=20, y=50, width=660, height=40)
        
        folder_label = tk.Label(
            folder_frame,
            text="Dossier",
            font=("Arial", 11, "bold"),
            bg='#4a2820',
            fg='white'
        )
        folder_label.place(x=10, y=8)
        
        folder_display = tk.Label(
            folder_frame,
            textvariable=self.download_folder,
            font=("Arial", 9),
            bg='#3a1810',
            fg='white',
            anchor='w'
        )
        folder_display.place(x=120, y=8, width=520, height=22)
        
        # Section Lien YouTube
        link_label = tk.Label(
            main_frame,
            text="Lien YouTube:",
            font=("Arial", 11, "bold"),
            bg='#2c1810',
            fg='white'
        )
        link_label.place(x=20, y=105)
        
        link_entry = tk.Entry(
            main_frame,
            textvariable=self.youtube_link,
            font=("Arial", 10),
            bg='white',
            fg='black',
            relief=tk.SOLID,
            bd=2
        )
        link_entry.place(x=130, y=105, width=550, height=25)
        
        # Dropdowns (Format et Qualité)
        dropdown_frame = tk.Frame(main_frame, bg='#2c1810')
        dropdown_frame.place(x=20, y=145)
        
        # Format dropdown
        self.format_var = tk.StringVar(value="MP4")
        format_combo = ttk.Combobox(
            dropdown_frame,
            textvariable=self.format_var,
            values=["MP4", "MP3", "WEBM", "MKV"],
            state="readonly",
            width=10,
            font=("Arial", 10)
        )
        format_combo.grid(row=0, column=0, padx=5)
        
        # Qualité dropdown
        self.quality_var = tk.StringVar(value="720p")
        quality_combo = ttk.Combobox(
            dropdown_frame,
            textvariable=self.quality_var,
            values=["1080p", "720p", "480p", "360p", "Best"],
            state="readonly",
            width=10,
            font=("Arial", 10)
        )
        quality_combo.grid(row=0, column=1, padx=5)
        
        # Navigateur dropdown (pour les cookies)
        self.browser_var = tk.StringVar(value="Aucun")
        browser_combo = ttk.Combobox(
            dropdown_frame,
            textvariable=self.browser_var,
            values=["Aucun", "chrome", "firefox", "edge", "opera", "brave", "cookies.txt"],
            state="readonly",
            width=12,
            font=("Arial", 10)
        )
        browser_combo.grid(row=0, column=2, padx=5)
        
        # Bouton Télécharger (dans le même frame)
        download_btn = tk.Button(
            dropdown_frame,
            text="Télécharger",
            font=("Arial", 11, "bold"),
            bg='#ff5722',
            fg='white',
            activebackground='#e64a19',
            activeforeground='white',
            relief=tk.RAISED,
            bd=3,
            cursor="hand2",
            command=self.start_download,
            width=12
        )
        download_btn.grid(row=0, column=3, padx=10)
        
        # Barre de progression
        progress_frame = tk.Frame(main_frame, bg='#3a1810', relief=tk.SUNKEN, bd=2)
        progress_frame.place(x=20, y=185, width=660, height=30)
        
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate'
        )
        self.progress_bar.place(x=5, y=5, width=550, height=18)
        
        self.progress_label = tk.Label(
            progress_frame,
            text="0%",
            font=("Arial", 10, "bold"),
            bg='#3a1810',
            fg='white'
        )
        self.progress_label.place(x=565, y=5)
        
        # Status label
        status_label = tk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Arial", 11, "bold"),
            bg='#2c1810',
            fg='white',
            anchor='w'
        )
        status_label.place(x=20, y=225)
        
        # Boutons de contrôle
        button_frame = tk.Frame(main_frame, bg='#2c1810')
        button_frame.place(x=340, y=225)
        
        # Bouton Pause
        self.pause_btn = tk.Button(
            button_frame,
            text="Pause",
            font=("Arial", 10, "bold"),
            bg='#5c6bc0',
            fg='white',
            activebackground='#3f51b5',
            activeforeground='white',
            relief=tk.RAISED,
            bd=2,
            cursor="hand2",
            width=10,
            command=self.pause_download
        )
        self.pause_btn.grid(row=0, column=0, padx=5)
        
        # Bouton Annuler
        self.cancel_btn = tk.Button(
            button_frame,
            text="Annuler",
            font=("Arial", 10, "bold"),
            bg='#7e7e7e',
            fg='white',
            activebackground='#616161',
            activeforeground='white',
            relief=tk.RAISED,
            bd=2,
            cursor="hand2",
            width=10,
            command=self.cancel_download
        )
        self.cancel_btn.grid(row=0, column=1, padx=5)
        
        # Bouton Effacer
        clear_btn = tk.Button(
            button_frame,
            text="Effacer",
            font=("Arial", 10, "bold"),
            bg='#f44336',
            fg='white',
            activebackground='#d32f2f',
            activeforeground='white',
            relief=tk.RAISED,
            bd=2,
            cursor="hand2",
            width=10,
            command=self.clear_fields
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Zone de texte pour les logs
        log_frame = tk.Frame(main_frame, bg='#1a0f0a', relief=tk.SUNKEN, bd=2)
        log_frame.place(x=20, y=270, width=660, height=210)
        
        self.log_text = tk.Text(
            log_frame,
            font=("Consolas", 9),
            bg='#1a0f0a',
            fg='#00ff00',
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(log_frame, command=self.log_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        # Bouton pour sélectionner le dossier (au clic sur le label)
        folder_display.bind("<Button-1>", lambda e: self.select_folder())
        
        # Message initial
        self.log("Bienvenue dans YouTube Downloader Pro!")
        self.log("Sélectionnez un dossier de destination et collez le lien YouTube.")
        
    def create_gradient(self):
        """Créer un dégradé de fond"""
        width = 700
        height = 500
        
        # Couleurs du dégradé (rouge-orange vers bleu-violet)
        for i in range(height):
            ratio = i / height
            # Rouge-orange en haut
            r1, g1, b1 = 139, 40, 16  # #8b2810
            # Bleu-violet en bas
            r2, g2, b2 = 63, 81, 181   # #3f51b5
            
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            
            color = f'#{r:02x}{g:02x}{b:02x}'
            self.canvas.create_line(0, i, width, i, fill=color)
    
    def select_folder(self):
        """Sélectionner le dossier de téléchargement"""
        folder = filedialog.askdirectory(title="Sélectionner le dossier de téléchargement")
        if folder:
            self.download_folder.set(folder)
            self.log(f"Dossier sélectionné: {folder}")
    
    def log(self, message):
        """Ajouter un message au log"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def progress_hook(self, d):
        """Hook pour la progression du téléchargement"""
        if self.is_cancelled:
            raise Exception("Téléchargement annulé")
            
        if d['status'] == 'downloading':
            try:
                # Extraire le pourcentage
                percent_str = d.get('_percent_str', '0%').strip().replace('%', '')
                percent = float(percent_str)
                self.progress_var.set(percent)
                self.progress_label.config(text=f"{int(percent)}%")
                
                # Informations de téléchargement
                downloaded = d.get('_downloaded_bytes_str', 'N/A')
                total = d.get('_total_bytes_str', 'N/A')
                speed = d.get('_speed_str', 'N/A')
                eta = d.get('_eta_str', 'N/A')
                
                self.status_var.set(f"Téléchargement... {downloaded}/{total} - {speed} - ETA: {eta}")
            except:
                pass
                
        elif d['status'] == 'finished':
            self.progress_var.set(100)
            self.progress_label.config(text="100%")
            self.status_var.set("Traitement final...")
            self.log("Téléchargement terminé! Traitement du fichier...")
    
    def download_video(self):
        """Télécharger la vidéo"""
        try:
            link = self.youtube_link.get().strip()
            folder = self.download_folder.get()
            
            if not link:
                messagebox.showerror("Erreur", "Veuillez entrer un lien YouTube!")
                return
            
            if folder == "Aucun dossier sélectionné":
                messagebox.showerror("Erreur", "Veuillez sélectionner un dossier de destination!")
                return
            
            self.log(f"Démarrage du téléchargement...")
            self.log(f"URL: {link}")
            self.status_var.set("Connexion...")
            
            # Configuration yt-dlp
            format_choice = self.format_var.get()
            quality = self.quality_var.get()
            
            # Récupérer le navigateur sélectionné pour les cookies
            browser = self.browser_var.get()
            
            # Configuration de base
            base_opts = {
                'format': 'bestaudio/best' if format_choice == "MP3" else None,
                'outtmpl': os.path.join(folder, '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'ffmpeg_location': self.ffmpeg_path,
            }
            
            # Gestion des cookies
            cookies_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cookies.txt')
            if browser == "cookies.txt":
                if os.path.exists(cookies_path):
                    self.log(f"Utilisation du fichier cookies.txt")
                    base_opts['cookiefile'] = cookies_path
                else:
                    self.log("⚠ Fichier cookies.txt non trouvé. Téléchargement sans cookies...")
            elif browser != "Aucun":
                self.log(f"Tentative d'utilisation des cookies de: {browser}")
                try:
                    base_opts['cookiesfrombrowser'] = (browser,)
                except Exception as e:
                    self.log(f"⚠ Impossible d'utiliser les cookies du navigateur: {str(e)}")
                    self.log("Téléchargement sans cookies...")
            else:
                self.log("Téléchargement sans cookies")
            
            if format_choice == "MP3":
                # Pour MP3, télécharger l'audio seulement avec FFmpeg local
                self.log(f"Utilisation de FFmpeg: {self.ffmpeg_path}")
                ydl_opts = base_opts.copy()
                ydl_opts['format'] = 'bestaudio/best'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            else:
                # Pour les vidéos, utiliser le meilleur format avec FFmpeg pour la fusion si nécessaire
                quality_map = {
                    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
                    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
                    "480p": "bestvideo[height<=480]+bestaudio/best[height<=480]",
                    "360p": "bestvideo[height<=360]+bestaudio/best[height<=360]",
                    "Best": "bestvideo+bestaudio/best"
                }
                
                ydl_opts = base_opts.copy()
                ydl_opts['format'] = quality_map.get(quality, 'bestvideo+bestaudio/best')
                ydl_opts['merge_output_format'] = format_choice.lower()
            
            # Télécharger
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(link, download=False)
                title = info.get('title', 'Vidéo')
                self.log(f"Titre: {title}")
                self.log(f"Format: {format_choice} | Qualité: {quality}")
                
                ydl.download([link])
            
            if not self.is_cancelled:
                self.progress_var.set(100)
                self.progress_label.config(text="100%")
                self.status_var.set("Est Prêt")
                self.log("✓ Téléchargement terminé avec succès!")
                messagebox.showinfo("Succès", f"Téléchargement terminé!\n\n{title}")
            
        except Exception as e:
            if not self.is_cancelled:
                self.log(f"✗ Erreur: {str(e)}")
                self.status_var.set("Erreur")
                messagebox.showerror("Erreur", f"Erreur lors du téléchargement:\n{str(e)}")
        finally:
            self.progress_var.set(0)
            self.progress_label.config(text="0%")
            if not self.is_cancelled:
                self.status_var.set("Est Prêt")
    
    def start_download(self):
        """Démarrer le téléchargement dans un thread"""
        if self.download_thread and self.download_thread.is_alive():
            messagebox.showwarning("Attention", "Un téléchargement est déjà en cours!")
            return
        
        self.is_cancelled = False
        self.is_paused = False
        self.download_thread = threading.Thread(target=self.download_video, daemon=True)
        self.download_thread.start()
    
    def pause_download(self):
        """Mettre en pause le téléchargement (non implémenté complètement)"""
        if self.is_paused:
            self.is_paused = False
            self.pause_btn.config(text="Pause")
            self.log("Reprise du téléchargement...")
            self.status_var.set("Téléchargement...")
        else:
            self.is_paused = True
            self.pause_btn.config(text="Reprendre")
            self.log("Téléchargement en pause...")
            self.status_var.set("En pause")
    
    def cancel_download(self):
        """Annuler le téléchargement"""
        if messagebox.askyesno("Confirmation", "Voulez-vous vraiment annuler le téléchargement?"):
            self.is_cancelled = True
            self.log("Téléchargement annulé par l'utilisateur")
            self.status_var.set("Annulé")
            self.progress_var.set(0)
            self.progress_label.config(text="0%")
    
    def clear_fields(self):
        """Effacer tous les champs"""
        self.youtube_link.set("")
        self.progress_var.set(0)
        self.progress_label.config(text="0%")
        self.status_var.set("Est Prêt")
        self.log_text.delete(1.0, tk.END)
        self.log("Champs effacés. Prêt pour un nouveau téléchargement.")


def main():
    root = tk.Tk()
    app = YouTubeDownloaderPro(root)
    root.mainloop()


if __name__ == "__main__":
    main()

