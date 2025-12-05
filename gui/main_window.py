
"""
MODUL 8: GUI make Tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

from models.player import Player
from models.titled_player import TitledPlayer
from models.match import Match
from utils.calculator import calculate_match_result, sort_standings, calculate_tournament_statistics
from utils.data_manager import MatchQueue, MatchHistory
from utils.validator import *
from utils.file_handler import FileHandler


class ChessTournamentGUI:
    COLORS = {
        'primary': '#2C3E50',      
        'secondary': '#34495E',    
        'success': '#27AE60',      
        'danger': '#E74C3C',       
        'warning': '#F39C12',      
        'info': '#3498DB',         
        'light': '#ECF0F1',        
        'dark': '#2C3E50',         
        'white': '#FFFFFF',
        'gold': '#F1C40F'          
    }
    
    def __init__(self):
        """
        Constructor - Inisialisasi GUI
        MODUL 5: Constructor
        MODUL 1: Variabel dengan tipe data berbeda
        """
        self.root = tk.Tk()
        self.players = []               
        self.matches = []              
        self.match_queue = MatchQueue()     
        self.match_history = MatchHistory() 
        self.file_handler = FileHandler()
        self.tournament_name = "CHESS TOURNAMENT 2025"  
        self.current_round = 1         
        
        self.setup_window()
        
        self.create_widgets()
        
        self.load_data()
        
        self.refresh_standings()
    
    def setup_window(self):
        """
        Setup window utama
        """
        self.root.title("♟️ Chess Tournament Manager")
        self.root.geometry("1400x800")
        self.root.configure(bg=self.COLORS['light'])
        
        self.root.minsize(1200, 700)
        
        self.center_window()
    
    def center_window(self):
        """
        Center window di layar
        """
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """
        Buat semua widgets GUI
        MODUL 8: GUI Components
        """
        self.create_header()
        
        main_container = tk.Frame(self.root, bg=self.COLORS['light'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_left_panel(main_container)

        self.create_right_panel(main_container)

        self.create_footer()
    
    def create_header(self):
        """
        Buat header dengan title dan info
        """
        header_frame = tk.Frame(self.root, bg=self.COLORS['primary'], height=100)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="♟️ CHESS TOURNAMENT MANAGER ♟️",
            font=("Arial", 28, "bold"),
            bg=self.COLORS['primary'],
            fg=self.COLORS['white']
        )
        title_label.pack(pady=10)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Sistem Manajemen Turnamen Catur dengan ELO Rating",
            font=("Arial", 12),
            bg=self.COLORS['primary'],
            fg=self.COLORS['light']
        )
        subtitle_label.pack()
    
    def create_left_panel(self, parent):
        """
        Buat panel kiri dengan buttons dan info
        """
        left_panel = tk.Frame(parent, bg=self.COLORS['secondary'], width=320)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)

        info_frame = tk.LabelFrame(
            left_panel,
            text="📊 Informasi Turnamen",
            font=("Arial", 11, "bold"),
            bg=self.COLORS['secondary'],
            fg=self.COLORS['white'],
            relief=tk.RAISED,
            bd=2
        )
        info_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.label_tournament = tk.Label(
            info_frame,
            text=f"🏆 {self.tournament_name}",
            font=("Arial", 10, "bold"),
            bg=self.COLORS['secondary'],
            fg=self.COLORS['gold'],
            wraplength=280
        )
        self.label_tournament.pack(pady=5)
        
        # Total players
        self.label_players = tk.Label(
            info_frame,
            text="👥 Total Pemain: 0",
            font=("Arial", 10),
            bg=self.COLORS['secondary'],
            fg=self.COLORS['white']
        )
        self.label_players.pack(pady=2)
        
        # Total matches
        self.label_matches = tk.Label(
            info_frame,
            text="⚔️ Total Pertandingan: 0",
            font=("Arial", 10),
            bg=self.COLORS['secondary'],
            fg=self.COLORS['white']
        )
        self.label_matches.pack(pady=2)
        
        # Current round
        self.label_round = tk.Label(
            info_frame,
            text=f"📍 Ronde Saat Ini: {self.current_round}",
            font=("Arial", 10),
            bg=self.COLORS['secondary'],
            fg=self.COLORS['white']
        )
        self.label_round.pack(pady=2)
        
        # Separator
        ttk.Separator(left_panel, orient='horizontal').pack(fill=tk.X, padx=10, pady=10)
        
        # === BUTTONS SECTION ===
        buttons_frame = tk.Frame(left_panel, bg=self.COLORS['secondary'])
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10)
        
        # Button style configuration
        button_config = {
            'font': ("Arial", 11, "bold"),
            'width': 25,
            'height': 2,
            'relief': tk.RAISED,
            'bd': 3,
            'cursor': 'hand2'
        }
        
        # Button: Add Player
        btn_add_player = tk.Button(
            buttons_frame,
            text="➕ Tambah Pemain",
            bg=self.COLORS['success'],
            fg=self.COLORS['white'],
            command=self.add_player_dialog,
            **button_config
        )
        btn_add_player.pack(pady=8)
        
        # Button: Add Titled Player
        btn_add_titled = tk.Button(
            buttons_frame,
            text="⭐ Tambah Pemain Bertitel",
            bg=self.COLORS['gold'],
            fg=self.COLORS['dark'],
            command=self.add_titled_player_dialog,
            **button_config
        )
        btn_add_titled.pack(pady=8)
        
        # Button: Input Match Result
        btn_input_match = tk.Button(
            buttons_frame,
            text="⚔️ Input Hasil Pertandingan",
            bg=self.COLORS['info'],
            fg=self.COLORS['white'],
            command=self.input_match_dialog,
            **button_config
        )
        btn_input_match.pack(pady=8)
        
        # Button: View Statistics
        btn_statistics = tk.Button(
            buttons_frame,
            text="📈 Lihat Statistik",
            bg=self.COLORS['warning'],
            fg=self.COLORS['white'],
            command=self.show_statistics,
            **button_config
        )
        btn_statistics.pack(pady=8)
        
        btn_history = tk.Button(
            buttons_frame,
            text="📜 Riwayat Pertandingan",
            bg='#9B59B6',
            fg=self.COLORS['white'],
            command=self.show_match_history,
            **button_config
        )
        btn_history.pack(pady=8)
        
        # Button: Delete Player
        btn_delete = tk.Button(
            buttons_frame,
            text="🗑️ Hapus Pemain",
            bg=self.COLORS['danger'],
            fg=self.COLORS['white'],
            command=self.delete_player,
            **button_config
        )
        btn_delete.pack(pady=8)
        
        # Separator
        ttk.Separator(buttons_frame, orient='horizontal').pack(fill=tk.X, pady=15)
        
        # Button: Save Data
        btn_save = tk.Button(
            buttons_frame,
            text="💾 Simpan Data",
            bg='#16A085',
            fg=self.COLORS['white'],
            command=self.save_data,
            font=("Arial", 10, "bold"),
            width=25,
            height=1
        )
        btn_save.pack(pady=5)
        
        btn_reset = tk.Button(
            buttons_frame,
            text="🔄 Reset Turnamen",
            bg='#95A5A6',
            fg=self.COLORS['white'],
            command=self.reset_tournament,
            font=("Arial", 10, "bold"),
            width=25,
            height=1
        )
        btn_reset.pack(pady=5)
        
        # Button: Exit
        btn_exit = tk.Button(
            buttons_frame,
            text="❌ Keluar",
            bg=self.COLORS['danger'],
            fg=self.COLORS['white'],
            command=self.exit_application,
            font=("Arial", 10, "bold"),
            width=25,
            height=1
        )
        btn_exit.pack(pady=5)
    
    def create_right_panel(self, parent):
        """
        Buat panel kanan dengan tabel standings
        """
        right_panel = tk.Frame(parent, bg=self.COLORS['light'])
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Title
        title_frame = tk.Frame(right_panel, bg=self.COLORS['info'], height=50)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🏆 KLASEMEN TURNAMEN",
            font=("Arial", 18, "bold"),
            bg=self.COLORS['info'],
            fg=self.COLORS['white']
        )
        title_label.pack(expand=True)
        
        # Search frame
        search_frame = tk.Frame(right_panel, bg=self.COLORS['light'])
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            search_frame,
            text="🔍 Cari Pemain:",
            font=("Arial", 10),
            bg=self.COLORS['light']
        ).pack(side=tk.LEFT, padx=5)
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_player())
        
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Arial", 10),
            width=30
        )
        search_entry.pack(side=tk.LEFT, padx=5)
        
        btn_refresh = tk.Button(
            search_frame,
            text="🔄 Refresh",
            command=self.refresh_standings,
            bg=self.COLORS['info'],
            fg=self.COLORS['white'],
            font=("Arial", 10),
            cursor='hand2'
        )
        btn_refresh.pack(side=tk.LEFT, padx=5)
        
        # Treeview (Table)
        tree_frame = tk.Frame(right_panel)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Define columns
        columns = ("Pos", "Nama", "Rating", "Poin", "Main", "Menang", "Seri", "Kalah", "Win Rate")
        
        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=20
        )
        
        # Configure columns
        column_widths = {
            "Pos": 60,
            "Nama": 250,
            "Rating": 100,
            "Poin": 80,
            "Main": 70,
            "Menang": 80,
            "Seri": 70,
            "Kalah": 80,
            "Win Rate": 100
        }
        
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_column(c))
            self.tree.column(col, width=column_widths[col], anchor=tk.CENTER)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Configure tag colors
        self.tree.tag_configure('gold', background='#FFD700', foreground='#000000')
        self.tree.tag_configure('silver', background='#C0C0C0', foreground='#000000')
        self.tree.tag_configure('bronze', background='#CD7F32', foreground='#FFFFFF')
        self.tree.tag_configure('even', background='#F0F0F0')
        self.tree.tag_configure('odd', background='#FFFFFF')
        
        # Bind double click
        self.tree.bind('<Double-1>', self.on_player_double_click)
        
        # Bind right click (context menu)
        self.tree.bind('<Button-3>', self.on_player_right_click)
    
    def create_footer(self):
        """
        Buat footer dengan credits
        """
        footer_frame = tk.Frame(self.root, bg=self.COLORS['primary'], height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_label = tk.Label(
            footer_frame,
            text="© 2025 Chess Tournament Manager | Tugas Akhir Praktikum Progdas",
            font=("Arial", 9),
            bg=self.COLORS['primary'],
            fg=self.COLORS['light']
        )
        footer_label.pack(expand=True)
    
    def refresh_standings(self):
        """
        Refresh tabel klasemen
        MODUL 3: Perulangan (for loop)
        """
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Sort players
        sorted_players = sort_standings(self.players)
        
        # MODUL 3: FOR LOOP - Insert data ke treeview
        for position, player in enumerate(sorted_players, start=1):
            name = player.get_name()
            rating = f"{player.get_rating():.0f}"
            points = f"{player.get_points():.1f}"
            total = player.get_total_matches()
            wins = player.get_wins()
            draws = player.get_draws()
            losses = player.get_losses()
            win_rate = f"{player.get_win_rate():.1f}%"
            
            values = (position, name, rating, points, total, wins, draws, losses, win_rate)
            
            # MODUL 2: Pengkondisian - tentukan tag color
            if position == 1:
                tag = 'gold'
            elif position == 2:
                tag = 'silver'
            elif position == 3:
                tag = 'bronze'
            elif position % 2 == 0:
                tag = 'even'
            else:
                tag = 'odd'
            
            self.tree.insert("", tk.END, values=values, tags=(tag,))
        
        # Update info labels
        self.update_info_labels()
    
    def update_info_labels(self):
        """
        Update label informasi
        MODUL 1: Variabel
        """
        self.label_players.config(text=f"👥 Total Pemain: {len(self.players)}")
        self.label_matches.config(text=f"⚔️ Total Pertandingan: {len(self.matches)}")
        self.label_round.config(text=f"📍 Ronde Saat Ini: {self.current_round}")
    
    def add_player_dialog(self):
        """
        Dialog untuk menambah pemain biasa
        MODUL 8: GUI Dialog
        MODUL 2: Validasi dengan if-else
        """
        dialog = tk.Toplevel(self.root)
        dialog.title("➕ Tambah Pemain")
        dialog.geometry("450x300")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (450 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f"450x300+{x}+{y}")
        
        # Title
        tk.Label(
            dialog,
            text="Tambah Pemain Baru",
            font=("Arial", 16, "bold"),
            bg=self.COLORS['light']
        ).pack(pady=20)
        
        # Form frame
        form_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        form_frame.pack(pady=10)
        
        # Nama
        tk.Label(
            form_frame,
            text="Nama Pemain:",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).grid(row=0, column=0, sticky='w', padx=10, pady=10)
        
        entry_name = tk.Entry(form_frame, font=("Arial", 11), width=25)
        entry_name.grid(row=0, column=1, padx=10, pady=10)
        entry_name.focus()
        
        # Rating
        tk.Label(
            form_frame,
            text="Rating ELO:",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).grid(row=1, column=0, sticky='w', padx=10, pady=10)
        
        entry_rating = tk.Entry(form_frame, font=("Arial", 11), width=25)
        entry_rating.grid(row=1, column=1, padx=10, pady=10)
        entry_rating.insert(0, "1500")
        
        def save_player():
            """
            Simpan pemain baru
            MODUL 2: Validasi dengan if-elif-else
            """
            name = entry_name.get().strip()
            rating = entry_rating.get().strip()
            
            # MODUL 2: Validasi nama
            is_valid, msg = validate_name(name)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            # MODUL 2: Validasi rating
            is_valid, msg, rating_value = validate_rating(rating)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            # MODUL 2: Cek duplikasi nama
            for player in self.players:
                if player.get_name().lower() == name.lower():
                    messagebox.showerror("Error", "Nama pemain sudah ada!", parent=dialog)
                    return
            
            # Buat player baru (MODUL 5: Object creation)
            player = Player(name, rating_value)
            self.players.append(player)
            
            messagebox.showinfo("Sukses", f"Pemain {name} berhasil ditambahkan!", parent=dialog)
            dialog.destroy()
            self.refresh_standings()
        
        # Buttons
        button_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        button_frame.pack(pady=20)
        
        tk.Button(
            button_frame,
            text="💾 Simpan",
            command=save_player,
            bg=self.COLORS['success'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Button(
            button_frame,
            text="❌ Batal",
            command=dialog.destroy,
            bg=self.COLORS['danger'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=10)
        
        # Bind Enter key
        dialog.bind('<Return>', lambda e: save_player())
    
    def add_titled_player_dialog(self):
        """
        Dialog untuk menambah pemain bertitel
        MODUL 5: Inheritance (TitledPlayer)
        """
        dialog = tk.Toplevel(self.root)
        dialog.title("⭐ Tambah Pemain Bertitel")
        dialog.geometry("450x400")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (450 // 2)
        y = (dialog.winfo_screenheight() // 2) - (400 // 2)
        dialog.geometry(f"450x400+{x}+{y}")
        
        # Title
        tk.Label(
            dialog,
            text="Tambah Pemain Bertitel",
            font=("Arial", 16, "bold"),
            bg=self.COLORS['light']
        ).pack(pady=20)
        
        # Form
        form_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        form_frame.pack(pady=10)
        
        # Nama
        tk.Label(form_frame, text="Nama:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=0, column=0, sticky='w', padx=10, pady=10)
        entry_name = tk.Entry(form_frame, font=("Arial", 11), width=25)
        entry_name.grid(row=0, column=1, padx=10, pady=10)
        entry_name.focus()
        
        # Rating
        tk.Label(form_frame, text="Rating:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=1, column=0, sticky='w', padx=10, pady=10)
        entry_rating = tk.Entry(form_frame, font=("Arial", 11), width=25)
        entry_rating.grid(row=1, column=1, padx=10, pady=10)
        entry_rating.insert(0, "2000")
        
        # Title
        tk.Label(form_frame, text="Gelar:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=2, column=0, sticky='w', padx=10, pady=10)
        
        titles = ['GM', 'IM', 'FM', 'CM', 'NM', 'WGM', 'WIM', 'WFM']
        combo_title = ttk.Combobox(form_frame, values=titles, font=("Arial", 11), width=23, state='readonly')
        combo_title.grid(row=2, column=1, padx=10, pady=10)
        combo_title.set('GM')
        
        def save_titled_player():
            name = entry_name.get().strip()
            rating = entry_rating.get().strip()
            title = combo_title.get()
            
            # Validasi
            is_valid, msg = validate_name(name)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            is_valid, msg, rating_value = validate_rating(rating)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            # Cek duplikasi
            for player in self.players:
                if player.get_name().lower() == name.lower():
                    messagebox.showerror("Error", "Nama sudah ada!", parent=dialog)
                    return
            
            # MODUL 5: Create TitledPlayer (Inheritance)
            player = TitledPlayer(name, rating_value, title)
            self.players.append(player)
            
            messagebox.showinfo("Sukses", f"{title} {name} berhasil ditambahkan!", parent=dialog)
            dialog.destroy()
            self.refresh_standings()
        
        # Buttons
        button_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="💾 Simpan", command=save_titled_player, bg=self.COLORS['success'], fg=self.COLORS['white'], font=("Arial", 11, "bold"), width=12, cursor='hand2').pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="❌ Batal", command=dialog.destroy, bg=self.COLORS['danger'], fg=self.COLORS['white'], font=("Arial", 11, "bold"), width=12, cursor='hand2').pack(side=tk.LEFT, padx=10)
    
# gui/main_window.py - PART 2 (Methods lanjutan)
# TAMBAHKAN CODE INI KE DALAM CLASS ChessTournamentGUI
# (Setelah method add_titled_player_dialog)

    def input_match_dialog(self):
        """
        Dialog untuk input hasil pertandingan
        MODUL 2: Pengkondisian
        MODUL 4: Function call
        """
        # MODUL 2: Validasi minimal pemain
        if len(self.players) < 2:
            messagebox.showwarning("Peringatan", "Minimal 2 pemain diperlukan untuk bertanding!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("⚔️ Input Hasil Pertandingan")
        dialog.geometry("500x450")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (450 // 2)
        dialog.geometry(f"500x450+{x}+{y}")
        
        # Title
        tk.Label(
            dialog,
            text="Input Hasil Pertandingan",
            font=("Arial", 16, "bold"),
            bg=self.COLORS['light']
        ).pack(pady=20)
        
        # Form
        form_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        form_frame.pack(pady=10)
        
        # Pemain White
        tk.Label(form_frame, text="Pemain White:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=0, column=0, sticky='w', padx=10, pady=10)
        
        player_names = [p.get_name() for p in self.players]
        combo_white = ttk.Combobox(form_frame, values=player_names, font=("Arial", 11), width=28, state='readonly')
        combo_white.grid(row=0, column=1, padx=10, pady=10)
        
        # Pemain Black
        tk.Label(form_frame, text="Pemain Black:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=1, column=0, sticky='w', padx=10, pady=10)
        
        combo_black = ttk.Combobox(form_frame, values=player_names, font=("Arial", 11), width=28, state='readonly')
        combo_black.grid(row=1, column=1, padx=10, pady=10)
        
        # Hasil pertandingan
        tk.Label(form_frame, text="Hasil:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=2, column=0, sticky='w', padx=10, pady=10)
        
        result_frame = tk.Frame(form_frame, bg=self.COLORS['light'])
        result_frame.grid(row=2, column=1, sticky='w', padx=10, pady=10)
        
        result_var = tk.StringVar(value="white_win")
        
        tk.Radiobutton(
            result_frame,
            text="White Menang",
            variable=result_var,
            value="white_win",
            font=("Arial", 10),
            bg=self.COLORS['light']
        ).pack(anchor='w')
        
        tk.Radiobutton(
            result_frame,
            text="Black Menang",
            variable=result_var,
            value="black_win",
            font=("Arial", 10),
            bg=self.COLORS['light']
        ).pack(anchor='w')
        
        tk.Radiobutton(
            result_frame,
            text="Seri (Draw)",
            variable=result_var,
            value="draw",
            font=("Arial", 10),
            bg=self.COLORS['light']
        ).pack(anchor='w')
        
        # Round number
        tk.Label(form_frame, text="Ronde:", font=("Arial", 11), bg=self.COLORS['light']).grid(row=3, column=0, sticky='w', padx=10, pady=10)
        
        entry_round = tk.Entry(form_frame, font=("Arial", 11), width=30)
        entry_round.grid(row=3, column=1, padx=10, pady=10)
        entry_round.insert(0, str(self.current_round))
        
        def save_match():
            white_name = combo_white.get()
            black_name = combo_black.get()
            result = result_var.get()
            round_num = entry_round.get()
            
            # MODUL 2: Validasi
            is_valid, msg = validate_players_different(white_name, black_name)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            is_valid, msg, round_value = validate_round_number(round_num)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            white_player = None
            black_player = None
            
            for player in self.players:
                if player.get_name() == white_name:
                    white_player = player
                if player.get_name() == black_name:
                    black_player = player
            
            calculate_match_result(result, white_player, black_player)
            
            match = Match(white_player, black_player, result)
            match.set_round_number(round_value)
            self.matches.append(match)
            
            match_data = {
                'white': white_name,
                'black': black_name,
                'result': result,
                'round': round_value,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.match_history.push(match_data)
            
            if round_value >= self.current_round:
                self.current_round = round_value + 1
            
            messagebox.showinfo("Sukses", f"Hasil pertandingan berhasil disimpan!\n\n{match.get_match_summary()}", parent=dialog)
            dialog.destroy()
            self.refresh_standings()
        
        button_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="💾 Simpan", command=save_match, bg=self.COLORS['success'], fg=self.COLORS['white'], font=("Arial", 11, "bold"), width=12, cursor='hand2').pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="❌ Batal", command=dialog.destroy, bg=self.COLORS['danger'], fg=self.COLORS['white'], font=("Arial", 11, "bold"), width=12, cursor='hand2').pack(side=tk.LEFT, padx=10)
    
    def show_statistics(self):
        """
        Tampilkan statistik turnamen
        MODUL 4: Function call
        """
        if len(self.players) == 0:
            messagebox.showinfo("Info", "Belum ada pemain!")
            return
        
        # MODUL 4: Calculate statistics
        stats = calculate_tournament_statistics(self.players)
        
        # Dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("📈 Statistik Turnamen")
        dialog.geometry("600x500")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        
        # Title
        tk.Label(
            dialog,
            text="📊 STATISTIK TURNAMEN",
            font=("Arial", 18, "bold"),
            bg=self.COLORS['info'],
            fg=self.COLORS['white']
        ).pack(fill=tk.X, pady=(0, 20))
        
        # Stats frame
        stats_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Display stats
        stats_text = f"""
        👥 Total Pemain: {stats['total_players']}
        
        ⚔️ Total Pertandingan: {stats['total_matches']}
        
        📊 Rating Rata-rata: {stats['average_rating']:.0f}
        
        🏆 Rating Tertinggi: {stats['highest_rating']:.0f}
           Pemain: {stats.get('highest_rated_player', '-')}
        
        📉 Rating Terendah: {stats['lowest_rating']:.0f}
        
        ⭐ Poin Rata-rata: {stats['average_points']:.1f}
        
        👑 Leading Player: {stats.get('leading_player', '-')}
           Poin: {stats['highest_points']:.1f}
        """
        
        tk.Label(
            stats_frame,
            text=stats_text,
            font=("Courier", 12),
            bg=self.COLORS['light'],
            justify=tk.LEFT
        ).pack(pady=20)
        
        # Close button
        tk.Button(
            dialog,
            text="Tutup",
            command=dialog.destroy,
            bg=self.COLORS['info'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=15
        ).pack(pady=10)
    
    def show_match_history(self):
        """
        Tampilkan riwayat pertandingan (dari Stack)
        MODUL 7: Stack
        """
        if self.match_history.is_empty():
            messagebox.showinfo("Info", "Belum ada riwayat pertandingan!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("📜 Riwayat Pertandingan")
        dialog.geometry("700x600")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        
        # Title
        tk.Label(
            dialog,
            text="📜 RIWAYAT PERTANDINGAN",
            font=("Arial", 18, "bold"),
            bg='#9B59B6',
            fg=self.COLORS['white']
        ).pack(fill=tk.X, pady=(0, 20))
        
        # Info
        tk.Label(
            dialog,
            text=f"Total: {self.match_history.size()} pertandingan",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).pack(pady=5)
        
        # Scrolled text
        text_frame = tk.Frame(dialog)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        text_widget = scrolledtext.ScrolledText(
            text_frame,
            font=("Courier", 10),
            wrap=tk.WORD,
            width=70,
            height=25
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # MODUL 7: Get all from Stack
        history = self.match_history.get_all()
        
        # MODUL 3: FOR LOOP - Display history
        for i, match in enumerate(reversed(history), 1):
            result_text = ""
            if match['result'] == 'white_win':
                result_text = f"{match['white']} MENANG"
            elif match['result'] == 'black_win':
                result_text = f"{match['black']} MENANG"
            else:
                result_text = "SERI"
            
            text = f"""
{'='*65}
Match #{i} - Ronde {match['round']} - {match['timestamp']}
White: {match['white']}
Black: {match['black']}
Hasil: {result_text}
{'='*65}

"""
            text_widget.insert(tk.END, text)
        
        text_widget.config(state=tk.DISABLED)
        
        btn_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        btn_frame.pack(pady=10)
        
        def undo_last_match():
            if self.match_history.is_empty():
                messagebox.showinfo("Info", "Tidak ada yang bisa di-undo!", parent=dialog)
                return
            
            confirm = messagebox.askyesno(
                parent=dialog
            )
            
            if confirm:
                # MODUL 7: Pop from Stack
                undone = self.match_history.pop()
                messagebox.showinfo("Sukses", f"Pertandingan di-undo:\n{undone['white']} vs {undone['black']}", parent=dialog)
                dialog.destroy()
                self.show_match_history()
        
        tk.Button(btn_frame, text="↩️ Undo Last Match", command=undo_last_match, bg=self.COLORS['warning'], fg=self.COLORS['white'], font=("Arial", 10, "bold"), width=18).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Tutup", command=dialog.destroy, bg=self.COLORS['info'], fg=self.COLORS['white'], font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=5)
    
    def delete_player(self):
        """
        Hapus pemain dari turnamen
        MODUL 2: Pengkondisian
        MODUL 3: Perulangan (cari & hapus)
        """
        if len(self.players) == 0:
            messagebox.showinfo("Info", "Tidak ada pemain!")
            return
        
        # Ambil selection
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih pemain yang akan dihapus!")
            return
        
        # Ambil nama dari selection
        item = self.tree.item(selected[0])
        player_name = item['values'][1]  # Kolom nama
        
        # Konfirmasi
        confirm = messagebox.askyesno(
            "Konfirmasi",
            f"Hapus pemain '{player_name}'?\n\nSemua data pertandingannya akan hilang!"
        )
        
        if confirm:
            # MODUL 3: Cari & hapus pemain
            for i, player in enumerate(self.players):
                if player.get_name() == player_name:
                    self.players.pop(i)
                    messagebox.showinfo("Sukses", f"Pemain '{player_name}' berhasil dihapus!")
                    self.refresh_standings()
                    return
    
    def save_data(self):
        """
        Simpan data ke file JSON
        """
        if len(self.players) == 0:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk disimpan!")
            return
        
        metadata = {
            'name': self.tournament_name,
            'current_round': self.current_round,
            'saved_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        success = self.file_handler.save_tournament_data(self.players, self.matches, metadata)
        
        if success:
            messagebox.showinfo("Sukses", "Data berhasil disimpan!")
        else:
            messagebox.showerror("Error", "Gagal menyimpan data!")
    
    def load_data(self):
        """
        Load data dari file JSON
        MODUL 2: Pengkondisian
        """
        if not self.file_handler.file_exists():
            return
        
        data = self.file_handler.load_tournament_data()
        
        if data:
            # Load players
            for player_data in data['players']:
                if player_data.get('is_titled', False):
                    player = TitledPlayer.from_dict(player_data)
                else:
                    player = Player.from_dict(player_data)
                self.players.append(player)
            
            # Load metadata
            if 'metadata' in data:
                self.current_round = data['metadata'].get('current_round', 1)
            
            print(f"✅ Loaded {len(self.players)} players")
    
    def reset_tournament(self):
        """
        Reset semua data turnamen
        """
        confirm = messagebox.askyesno(
            "Konfirmasi",
            "Reset semua data turnamen?\n\nSemua pemain dan pertandingan akan dihapus!\n\nTindakan ini tidak dapat dibatalkan!"
        )
        
        if confirm:
            self.players.clear()
            self.matches.clear()
            self.match_queue.clear()
            self.match_history.clear()
            self.current_round = 1
            
            self.refresh_standings()
            messagebox.showinfo("Sukses", "Turnamen berhasil di-reset!")
    
    def exit_application(self):
        """
        Keluar dari aplikasi
        """
        confirm = messagebox.askyesno(
            "Konfirmasi",
            "Keluar dari aplikasi?\n\nPastikan data sudah disimpan!"
        )
        
        if confirm:
            self.root.quit()
    
    def search_player(self):
        """
        Search pemain di tabel
        MODUL 3: Perulangan
        """
        search_term = self.search_var.get().lower()
        
        # Clear selection
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter players
        sorted_players = sort_standings(self.players)
        
        position = 1
        for player in sorted_players:
            name = player.get_name().lower()
            
            # MODUL 2: IF - cek apakah match search
            if search_term in name or search_term == "":
                rating = f"{player.get_rating():.0f}"
                points = f"{player.get_points():.1f}"
                total = player.get_total_matches()
                wins = player.get_wins()
                draws = player.get_draws()
                losses = player.get_losses()
                win_rate = f"{player.get_win_rate():.1f}%"
                
                values = (position, player.get_name(), rating, points, total, wins, draws, losses, win_rate)
                self.tree.insert("", tk.END, values=values)
                position += 1
    
    def sort_column(self, col):
        """
        Sort tabel berdasarkan kolom
        """
        # Simple refresh (already sorted by points)
        self.refresh_standings()
    
    def on_player_double_click(self, event):
        """
        Handle double click pada pemain
        """
        selected = self.tree.selection()
        if not selected:
            return
        
        item = self.tree.item(selected[0])
        player_name = item['values'][1]
        
        # Cari player
        for player in self.players:
            if player.get_name() == player_name:
                self.show_player_details(player)
                return
    
    def on_player_right_click(self, event):
        """
        Handle right click pada pemain untuk context menu
        """
        selected = self.tree.selection()
        if not selected:
            return
        
        item = self.tree.item(selected[0])
        player_name = item['values'][1]
        
        # Cari player
        for player in self.players:
            if player.get_name() == player_name:
                self.show_context_menu(event, player)
                return
    
    def show_context_menu(self, event, player):
        """
        Tampilkan context menu (right-click menu)
        """
        context_menu = tk.Menu(self.root, tearoff=0)
        
        context_menu.add_command(
            label="📝 Edit Player",
            command=lambda: self.edit_player_dialog(player)
        )
        context_menu.add_command(
            label="👤 Lihat Detail",
            command=lambda: self.show_player_details(player)
        )
        context_menu.add_separator()
        context_menu.add_command(
            label="🗑️ Hapus",
            command=lambda: self.delete_specific_player(player)
        )
        
        # Tampilkan menu di posisi mouse
        try:
            context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            context_menu.grab_release()
    
    def edit_player_dialog(self, player):
        """
        Dialog untuk edit data player
        """
        from models.titled_player import TitledPlayer
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"📝 Edit Player")
        dialog.geometry("500x450")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (450 // 2)
        dialog.geometry(f"500x450+{x}+{y}")
        
        # Get actual name (without title prefix if TitledPlayer)
        actual_name = player.get_name()
        if isinstance(player, TitledPlayer):
            # Remove title prefix (e.g., "GM John" -> "John")
            title = player.get_title()
            actual_name = actual_name.replace(title + " ", "", 1)
        
        # Title
        tk.Label(
            dialog,
            text=f"✏️ Edit Data Player",
            font=("Arial", 16, "bold"),
            bg=self.COLORS['light']
        ).pack(pady=20)
        
        # Form frame
        form_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        form_frame.pack(pady=10)
        
        # Nama
        tk.Label(
            form_frame,
            text="Nama Pemain:",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).grid(row=0, column=0, sticky='w', padx=10, pady=10)
        
        entry_name = tk.Entry(form_frame, font=("Arial", 11), width=30)
        entry_name.grid(row=0, column=1, padx=10, pady=10)
        entry_name.insert(0, actual_name)
        
        # Rating
        tk.Label(
            form_frame,
            text="Rating ELO:",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).grid(row=1, column=0, sticky='w', padx=10, pady=10)
        
        entry_rating = tk.Entry(form_frame, font=("Arial", 11), width=30)
        entry_rating.grid(row=1, column=1, padx=10, pady=10)
        entry_rating.insert(0, f"{player.get_rating():.0f}")
        
        # Poin
        tk.Label(
            form_frame,
            text="Poin:",
            font=("Arial", 11),
            bg=self.COLORS['light']
        ).grid(row=2, column=0, sticky='w', padx=10, pady=10)
        
        entry_points = tk.Entry(form_frame, font=("Arial", 11), width=30)
        entry_points.grid(row=2, column=1, padx=10, pady=10)
        entry_points.insert(0, f"{player.get_points():.1f}")
        
        # Title (untuk titled player)
        title_label = tk.Label(
            form_frame,
            text="Gelar (opsional):",
            font=("Arial", 11),
            bg=self.COLORS['light']
        )
        title_label.grid(row=3, column=0, sticky='w', padx=10, pady=10)
        
        titles = ['None', 'GM', 'IM', 'FM', 'CM', 'NM', 'WGM', 'WIM', 'WFM']
        combo_title = ttk.Combobox(form_frame, values=titles, font=("Arial", 11), width=28, state='readonly')
        combo_title.grid(row=3, column=1, padx=10, pady=10)
        
        # Set current title jika titled player
        if isinstance(player, TitledPlayer):
            combo_title.set(player.get_title())
        else:
            combo_title.set('None')
        
        def save_changes():
            """
            Simpan perubahan player
            MODUL 2: Validasi
            MODUL 6: Setter
            """
            new_name = entry_name.get().strip()
            new_rating = entry_rating.get().strip()
            new_points = entry_points.get().strip()
            new_title = combo_title.get()
            
            # MODUL 2: Validasi nama
            is_valid, msg = validate_name(new_name)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            # MODUL 2: Validasi rating
            is_valid, msg, rating_value = validate_rating(new_rating)
            if not is_valid:
                messagebox.showerror("Error", msg, parent=dialog)
                return
            
            # MODUL 2: Validasi poin
            try:
                points_value = float(new_points)
                if points_value < 0:
                    messagebox.showerror("Error", "Poin tidak boleh negatif!", parent=dialog)
                    return
            except ValueError:
                messagebox.showerror("Error", "Poin harus berupa angka!", parent=dialog)
                return
            
            # Check duplikasi nama (jika nama diubah)
            if new_name != actual_name:
                for p in self.players:
                    p_name = p.get_name()
                    if isinstance(p, TitledPlayer):
                        p_name = p_name.replace(p.get_title() + " ", "", 1)
                    
                    if p_name.lower() == new_name.lower() and p is not player:
                        messagebox.showerror("Error", "Nama pemain sudah ada!", parent=dialog)
                        return
            
            # MODUL 6: Update player menggunakan setter
            if isinstance(player, TitledPlayer):
                player._Player__name = new_name
            else:
                player.set_name(new_name)
            
            player.set_rating(rating_value)
            player.set_points(points_value)
            
            # Handle title changes
            if new_title != 'None':
                if not isinstance(player, TitledPlayer):
                    # Konversi ke TitledPlayer
                    titled_player = TitledPlayer(
                        new_name,
                        rating_value,
                        new_title
                    )
                    titled_player.set_points(points_value)
                    titled_player._Player__wins = player.get_wins()
                    titled_player._Player__draws = player.get_draws()
                    titled_player._Player__losses = player.get_losses()
                    titled_player._Player__match_history = player.get_match_history()
                    
                    # Replace player di list
                    for i, p in enumerate(self.players):
                        if p is player:
                            self.players[i] = titled_player
                            break
                else:
                    # Update title pada TitledPlayer yang sudah ada
                    player.set_title(new_title)
            elif isinstance(player, TitledPlayer) and new_title == 'None':
                # Konversi dari TitledPlayer ke Player biasa
                regular_player = Player(
                    new_name,
                    rating_value
                )
                regular_player.set_points(points_value)
                regular_player._Player__wins = player.get_wins()
                regular_player._Player__draws = player.get_draws()
                regular_player._Player__losses = player.get_losses()
                regular_player._Player__match_history = player.get_match_history()
                
                # Replace player di list
                for i, p in enumerate(self.players):
                    if p is player:
                        self.players[i] = regular_player
                        break
            
            messagebox.showinfo("Sukses", f"Data pemain '{new_name}' berhasil diupdate!", parent=dialog)
            dialog.destroy()
            self.refresh_standings()
        
        # Buttons
        button_frame = tk.Frame(dialog, bg=self.COLORS['light'])
        button_frame.pack(pady=20)
        
        tk.Button(
            button_frame,
            text="💾 Simpan",
            command=save_changes,
            bg=self.COLORS['success'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Button(
            button_frame,
            text="❌ Batal",
            command=dialog.destroy,
            bg=self.COLORS['danger'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=10)
        
        # Bind Enter key
        dialog.bind('<Return>', lambda e: save_changes())
    
    def delete_specific_player(self, player):
        """
        Hapus player tertentu
        MODUL 2: Konfirmasi dan validasi
        """
        player_name = player.get_name()
        
        confirm = messagebox.askyesno(
            "Konfirmasi",
            f"Hapus pemain '{player_name}'?\n\nSemua data pertandingannya akan hilang!"
        )
        
        if confirm:
            # MODUL 3: Cari & hapus pemain
            for i, p in enumerate(self.players):
                if p.get_name() == player_name:
                    self.players.pop(i)
                    messagebox.showinfo("Sukses", f"Pemain '{player_name}' berhasil dihapus!")
                    self.refresh_standings()
                    return
    
    def show_player_details(self, player):
        """
        Tampilkan detail pemain
        """
        dialog = tk.Toplevel(self.root)
        dialog.title(f"👤 Detail: {player.get_name()}")
        dialog.geometry("500x600")
        dialog.configure(bg=self.COLORS['light'])
        dialog.transient(self.root)
        
        # Title
        tk.Label(
            dialog,
            text=f"👤 {player.get_name()}",
            font=("Arial", 18, "bold"),
            bg=self.COLORS['info'],
            fg=self.COLORS['white']
        ).pack(fill=tk.X, pady=(0, 20))
        
        # Details
        details = player.display_info()
        
        tk.Label(
            dialog,
            text=details,
            font=("Courier", 11),
            bg=self.COLORS['light'],
            justify=tk.LEFT
        ).pack(pady=20)
        
        # Match history
        history = player.get_match_history()
        
        if history:
            tk.Label(
                dialog,
                text="📜 Riwayat Pertandingan:",
                font=("Arial", 12, "bold"),
                bg=self.COLORS['light']
            ).pack(pady=10)
            
            text_widget = scrolledtext.ScrolledText(
                dialog,
                font=("Courier", 9),
                wrap=tk.WORD,
                width=55,
                height=15
            )
            text_widget.pack(padx=20, pady=10)
            
            for i, match in enumerate(history, 1):
                text = f"{i}. vs {match['opponent']} ({match['color']}) - {match['result'].upper()}\n"
                text_widget.insert(tk.END, text)
            
            text_widget.config(state=tk.DISABLED)
        
        tk.Button(
            dialog,
            text="Tutup",
            command=dialog.destroy,
            bg=self.COLORS['info'],
            fg=self.COLORS['white'],
            font=("Arial", 11, "bold"),
            width=15
        ).pack(pady=10)
    
    def run(self):
        """
        Jalankan aplikasi
        """
        self.root.mainloop()


# END OF CLASS ChessTournamentGUI