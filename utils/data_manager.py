# utils/data_manager.py
"""
Data Structures: Stack & Queue
Modul 7: Stack dan Queue
Modul 1: Array/List
"""


class MatchQueue:
    def __init__(self):
        """
        Constructor - inisialisasi queue kosong
        MODUL 1: Array/List
        """
        self.__queue = []  # Private 
    
    def enqueue(self, match_data):
        self.__queue.append(match_data)
        print(f"✅ Pertandingan ditambahkan ke antrian: {match_data}")
    
    def dequeue(self):
        if self.is_empty():
            print("⚠️ Antrian kosong!")
            return None
        
        match = self.__queue.pop(0)  # Pop dari index 0 (depan)
        print(f"✅ Pertandingan diambil dari antrian: {match}")
        return match
    
    def peek(self):
        if self.is_empty():
            return None
        return self.__queue[0]
    
    def is_empty(self):
        """
        Cek apakah queue kosong
        
        Returns:
            bool: True jika kosong, False jika ada isi
        """
        return len(self.__queue) == 0
    
    def size(self):
        """
        Ambil jumlah pertandingan dalam antrian
        
        Returns:
            int: Jumlah pertandingan
        """
        return len(self.__queue)
    
    def clear(self):
        """
        Kosongkan antrian
        """
        self.__queue.clear()
        print("✅ Antrian dikosongkan")
    
    def get_all(self):
        """
        Ambil semua pertandingan dalam antrian (tanpa menghapus)
        
        Returns:
            list: Copy of queue
        """
        return self.__queue.copy()
    
    def __str__(self):
        """String representation"""
        if self.is_empty():
            return "Queue: []"
        return f"Queue: {self.__queue}"
    
    def __len__(self):
        """Support untuk len()"""
        return self.size()


class MatchHistory:
    """
    Stack untuk menyimpan riwayat pertandingan (LIFO - Last In First Out)
    Digunakan untuk undo pertandingan terakhir
    
    MODUL 7: STACK
    """
    
    def __init__(self, max_size=100):
        """
        Constructor - inisialisasi stack kosong
        
        Args:
            max_size (int): Maksimal ukuran stack (default 100)
        
        MODUL 1: Array/List
        """
        self.__stack = []  # Private list untuk menyimpan data
        self.__max_size = max_size
    
    def push(self, match_data):
        """
        Tambahkan pertandingan ke stack (di atas)
        
        Args:
            match_data: Data pertandingan (dict atau Match object)
        """
        if self.is_full():
            print(f"⚠️ Stack penuh! Maksimal {self.__max_size} pertandingan")
            # Hapus yang paling bawah jika penuh
            self.__stack.pop(0)
        
        self.__stack.append(match_data)
        print(f"✅ Pertandingan ditambahkan ke history: {match_data}")
    
    def pop(self):
        """
        Ambil dan hapus pertandingan terakhir dari stack (dari atas)
        Untuk UNDO pertandingan
        
        Returns:
            Data pertandingan atau None jika stack kosong
        """
        if self.is_empty():
            print("⚠️ History kosong! Tidak ada yang bisa di-undo")
            return None
        
        match = self.__stack.pop()  # Pop dari belakang (atas stack)
        print(f"✅ Undo pertandingan: {match}")
        return match
    
    def peek(self):
        """
        Lihat pertandingan terakhir tanpa menghapusnya
        
        Returns:
            Data pertandingan atau None jika stack kosong
        """
        if self.is_empty():
            return None
        return self.__stack[-1]  # Element terakhir
    
    def is_empty(self):
        """
        Cek apakah stack kosong
        
        Returns:
            bool: True jika kosong, False jika ada isi
        """
        return len(self.__stack) == 0
    
    def is_full(self):
        """
        Cek apakah stack penuh
        
        Returns:
            bool: True jika penuh, False jika belum
        """
        return len(self.__stack) >= self.__max_size
    
    def size(self):
        """
        Ambil jumlah pertandingan dalam history
        
        Returns:
            int: Jumlah pertandingan
        """
        return len(self.__stack)
    
    def clear(self):
        """
        Kosongkan history
        """
        self.__stack.clear()
        print("✅ History dikosongkan")
    
    def get_all(self):
        """
        Ambil semua pertandingan dalam history (tanpa menghapus)
        
        Returns:
            list: Copy of stack (dari terbaru ke terlama)
        """
        return self.__stack.copy()
    
    def get_recent(self, n=5):
        """
        Ambil N pertandingan terakhir
        
        Args:
            n (int): Jumlah pertandingan yang diambil
        
        Returns:
            list: List of recent matches
        """
        if n > self.size():
            n = self.size()
        return self.__stack[-n:]  # Ambil n element terakhir
    
    def __str__(self):
        """String representation"""
        if self.is_empty():
            return "Stack: []"
        return f"Stack (size={self.size()}): {self.__stack[-5:]}"  # Show last 5
    
    def __len__(self):
        """Support untuk len()"""
        return self.size()


# ============================================
# CONTOH PENGGUNAAN (untuk testing)
# ============================================

def example_usage():
    """
    Contoh penggunaan Queue dan Stack
    """
    print("\n" + "="*60)
    print("CONTOH PENGGUNAAN QUEUE (Antrian Pertandingan)")
    print("="*60)
    
    # Buat queue
    queue = MatchQueue()
    
    # Tambahkan pertandingan
    queue.enqueue({"white": "Ahmad", "black": "Budi"})
    queue.enqueue({"white": "Citra", "black": "Deni"})
    queue.enqueue({"white": "Eka", "black": "Farel"})
    
    print(f"\nUkuran queue: {queue.size()}")
    print(f"Pertandingan berikutnya: {queue.peek()}")
    
    # Proses pertandingan satu per satu
    print("\n--- Memproses pertandingan ---")
    while not queue.is_empty():
        match = queue.dequeue()
        print(f"Memainkan: {match}")
    
    print("\n" + "="*60)
    print("CONTOH PENGGUNAAN STACK (History Pertandingan)")
    print("="*60)
    
    # Buat stack
    history = MatchHistory()
    
    # Tambahkan ke history
    history.push({"white": "Ahmad", "black": "Budi", "result": "white_win"})
    history.push({"white": "Citra", "black": "Deni", "result": "draw"})
    history.push({"white": "Eka", "black": "Farel", "result": "black_win"})
    
    print(f"\nUkuran history: {history.size()}")
    print(f"Pertandingan terakhir: {history.peek()}")
    
    # Undo pertandingan terakhir
    print("\n--- Undo pertandingan terakhir ---")
    undone = history.pop()
    print(f"Di-undo: {undone}")
    print(f"Ukuran history sekarang: {history.size()}")
    
    # Tampilkan recent matches
    print(f"\nRecent matches: {history.get_recent(2)}")


if __name__ == "__main__":
    # Run example jika file ini dijalankan langsung
    example_usage()