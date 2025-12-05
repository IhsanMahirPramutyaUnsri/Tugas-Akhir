# utils/file_handler.py
"""
File Handler untuk Save/Load data
Modul 2: Pengkondisian (exception handling)
"""

import json
import os
from datetime import datetime


class FileHandler:
    """
    Class untuk handle save/load data ke/dari JSON file
    """
    
    def __init__(self, file_path="data/tournament_data.json"):
        """
        Constructor
        
        Args:
            file_path (str): Path ke file JSON
        """
        self.__file_path = file_path
        self.__ensure_data_directory()
    
    def __ensure_data_directory(self):
        """
        Pastikan direktori 'data' ada
        MODUL 2: Pengkondisian
        """
        directory = os.path.dirname(self.__file_path)
        
        # MODUL 2: IF - cek apakah direktori ada
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Direktori '{directory}' berhasil dibuat")
    
    def save_tournament_data(self, players, matches=None, metadata=None):
        """
        Save data turnamen ke file JSON
        
        Args:
            players (list): List of Player objects
            matches (list): List of Match objects (optional)
            metadata (dict): Data tambahan (optional)
        
        Returns:
            bool: True jika berhasil, False jika gagal
        
        MODUL 2: Pengkondisian (try-except)
        """
        try:
            # Konversi players ke dictionary
            players_data = []
            for player in players:
                players_data.append(player.to_dict())
            
            # Konversi matches ke dictionary (jika ada)
            matches_data = []
            if matches:
                for match in matches:
                    matches_data.append(match.to_dict())
            
            # Buat data lengkap
            data = {
                'tournament_name': metadata.get('name', 'Chess Tournament') if metadata else 'Chess Tournament',
                'last_updated': datetime.now().isoformat(),
                'total_players': len(players),
                'total_matches': len(matches) if matches else 0,
                'players': players_data,
                'matches': matches_data,
                'metadata': metadata if metadata else {}
            }
            
            # Save ke file
            with open(self.__file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            
            print(f"✅ Data berhasil disimpan ke {self.__file_path}")
            return True
            
        except Exception as e:
            print(f"❌ Error saat menyimpan data: {str(e)}")
            return False
    
    def load_tournament_data(self):
        """
        Load data turnamen dari file JSON
        
        Returns:
            dict: Data turnamen atau None jika gagal/file tidak ada
        
        MODUL 2: Pengkondisian (try-except, if-else)
        """
        # MODUL 2: IF - cek apakah file ada
        if not os.path.exists(self.__file_path):
            print(f"⚠️ File tidak ditemukan: {self.__file_path}")
            return None
        
        try:
            # Load dari file
            with open(self.__file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print(f"✅ Data berhasil dimuat dari {self.__file_path}")
            return data
            
        except json.JSONDecodeError as e:
            print(f"❌ Error: File JSON tidak valid - {str(e)}")
            return None
        except Exception as e:
            print(f"❌ Error saat memuat data: {str(e)}")
            return None
    
    def file_exists(self):
        """
        Cek apakah file save ada
        
        Returns:
            bool: True jika file ada, False jika tidak
        
        MODUL 2: Pengkondisian
        """
        return os.path.exists(self.__file_path)
    
    def delete_save_file(self):
        """
        Hapus file save
        
        Returns:
            bool: True jika berhasil, False jika gagal
        
        MODUL 2: Pengkondisian
        """
        try:
            # MODUL 2: IF - cek apakah file ada
            if self.file_exists():
                os.remove(self.__file_path)
                print(f"✅ File {self.__file_path} berhasil dihapus")
                return True
            else:
                print(f"⚠️ File tidak ditemukan: {self.__file_path}")
                return False
                
        except Exception as e:
            print(f"❌ Error saat menghapus file: {str(e)}")
            return False
    
    def backup_save_file(self):
        """
        Buat backup file save
        
        Returns:
            str: Path file backup atau None jika gagal
        
        MODUL 2: Pengkondisian
        """
        try:
            # MODUL 2: IF - cek apakah file ada
            if not self.file_exists():
                print("⚠️ Tidak ada file yang di-backup")
                return None
            
            # Buat nama file backup dengan timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = self.__file_path.replace('.json', f'_backup_{timestamp}.json')
            
            # Copy file
            import shutil
            shutil.copy2(self.__file_path, backup_path)
            
            print(f"✅ Backup berhasil dibuat: {backup_path}")
            return backup_path
            
        except Exception as e:
            print(f"❌ Error saat membuat backup: {str(e)}")
            return None
    
    def get_file_info(self):
        """
        Ambil informasi file save
        
        Returns:
            dict: Informasi file atau None jika file tidak ada
        
        MODUL 2: Pengkondisian
        """
        # MODUL 2: IF - cek file ada
        if not self.file_exists():
            return None
        
        try:
            # Ambil ukuran file
            file_size = os.path.getsize(self.__file_path)
            
            # Ambil waktu modifikasi terakhir
            modified_time = os.path.getmtime(self.__file_path)
            modified_datetime = datetime.fromtimestamp(modified_time)
            
            info = {
                'path': self.__file_path,
                'size_bytes': file_size,
                'size_kb': round(file_size / 1024, 2),
                'last_modified': modified_datetime.strftime("%Y-%m-%d %H:%M:%S")
            }
            
            return info
            
        except Exception as e:
            print(f"❌ Error saat mengambil info file: {str(e)}")
            return None
    
    def export_to_text(self, players, output_path="data/standings.txt"):
        """
        Export klasemen ke file text
        
        Args:
            players (list): List of Player objects (sorted)
            output_path (str): Path output file
        
        Returns:
            bool: True jika berhasil
        
        MODUL 2: Pengkondisian
        MODUL 3: Perulangan
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                # Header
                f.write("="*80 + "\n")
                f.write("KLASEMEN TURNAMEN CATUR\n")
                f.write(f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("="*80 + "\n\n")
                
                # Table header
                f.write(f"{'Pos':<5} {'Nama':<25} {'Rating':<10} {'Poin':<8} {'W':<5} {'D':<5} {'L':<5}\n")
                f.write("-"*80 + "\n")
                
                # MODUL 3: FOR LOOP - tulis data pemain
                for pos, player in enumerate(players, 1):
                    name = player.get_name()
                    rating = player.get_rating()
                    points = player.get_points()
                    wins = player.get_wins()
                    draws = player.get_draws()
                    losses = player.get_losses()
                    
                    line = f"{pos:<5} {name:<25} {rating:<10.0f} {points:<8.1f} {wins:<5} {draws:<5} {losses:<5}\n"
                    f.write(line)
                
                f.write("="*80 + "\n")
            
            print(f"✅ Klasemen berhasil di-export ke {output_path}")
            return True
            
        except Exception as e:
            print(f"❌ Error saat export: {str(e)}")
            return False
    
    def get_file_path(self):
        """Get file path"""
        return self.__file_path
    
    def set_file_path(self, new_path):
        """Set file path baru"""
        self.__file_path = new_path
        self.__ensure_data_directory()


# ============================================
# CONTOH PENGGUNAAN (untuk testing)
# ============================================

def test_file_handler():
    """
    Test FileHandler
    """
    from models.player import Player
    
    print("\n" + "="*60)
    print("TESTING FILE HANDLER")
    print("="*60)
    
    # Buat FileHandler
    fh = FileHandler("data/test_tournament.json")
    
    # Buat sample players
    players = [
        Player("Ahmad", 1800),
        Player("Budi", 1750),
        Player("Citra", 1900)
    ]
    
    # Tambahkan beberapa hasil
    players[0].add_win()
    players[1].add_draw()
    players[2].add_win()
    players[2].add_win()
    
    # Test save
    print("\n1. Test Save:")
    metadata = {'name': 'Test Tournament', 'date': '2025-12-01'}
    success = fh.save_tournament_data(players, metadata=metadata)
    
    # Test load
    print("\n2. Test Load:")
    data = fh.load_tournament_data()
    if data:
        print(f"   Turnamen: {data['tournament_name']}")
        print(f"   Total Pemain: {data['total_players']}")
        print(f"   Last Updated: {data['last_updated']}")
    
    # Test file info
    print("\n3. Test File Info:")
    info = fh.get_file_info()
    if info:
        print(f"   Path: {info['path']}")
        print(f"   Size: {info['size_kb']} KB")
        print(f"   Modified: {info['last_modified']}")
    
    # Test export to text
    print("\n4. Test Export to Text:")
    fh.export_to_text(players, "data/test_standings.txt")
    
    # Test backup
    print("\n5. Test Backup:")
    backup_path = fh.backup_save_file()


if __name__ == "__main__":
    # Run test jika file ini dijalankan langsung
    test_file_handler()