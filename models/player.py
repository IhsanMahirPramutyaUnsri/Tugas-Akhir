from .participant import Participant


class Player(Participant):
    def __init__(self, name, rating=1500):
        self.__name = name       #string 
        self.__rating = rating   #pake float
        self.__points = 0.0             
        self.__wins = 0           #integer      
        self.__draws = 0                
        self.__losses = 0               
        self.__match_history = []       
    
    # G
    def get_name(self):
        return self.__name
    
    def get_rating(self):
        return self.__rating
    
    def get_points(self):
        return self.__points
    
    def get_wins(self):
        return self.__wins
    
    def get_draws(self):
        return self.__draws
    
    def get_losses(self):
        return self.__losses
    
    def get_match_history(self):
        """Ambil riwayat pertandingan"""
        return self.__match_history
    
    # setter Modul 6 
    def set_name(self, name):
        """Set nama pemain"""
        if name and isinstance(name, str):
            self.__name = name
        else:
            raise ValueError("Nama harus berupa string dan tidak boleh kosong!")
    
    def set_rating(self, rating):
        """Set rating pemain"""
        if rating >= 0:
            self.__rating = rating
        else:
            raise ValueError("Rating tidak boleh negatif!")
    
    def set_points(self, points):
        """Set poin pemain"""
        if points >= 0:
            self.__points = points
        else:
            raise ValueError("Poin tidak boleh negatif!")
    
    def add_win(self):
        """Tambah jumlah kemenangan"""
        self.__wins += 1
        self.__points += 1.0
    
    def add_draw(self):
        """Tambah jumlah seri"""
        self.__draws += 1
        self.__points += 0.5
    
    def add_loss(self):
        """Tambah jumlah kekalahan"""
        self.__losses += 1
    
    def add_match_to_history(self, opponent_name, result, color):
        """
        Tambah pertandingan ke history
        
        Args:
            opponent_name (str): Nama lawan
            result (str): Hasil (win/draw/loss)
            color (str): Warna yang dimainkan (white/black)
        """
        match_data = {
            'opponent': opponent_name,
            'result': result,
            'color': color
        }
        self.__match_history.append(match_data)
    
    def get_total_matches(self):
        """Hitung total pertandingan"""
        return self.__wins + self.__draws + self.__losses
    
    def get_win_rate(self):
        """Hitung win rate (persentase kemenangan)"""
        total = self.get_total_matches()
        if total == 0:
            return 0.0
        return (self.__wins / total) * 100
    
    #abstrak modul 6
    def calculate_score(self):
        """
        Implementasi dari abstract method
        Menghitung skor berdasarkan sistem poin catur
        """
        return self.__points
    
    def display_info(self):
        """
        Implementasi dari abstract method
        Menampilkan informasi lengkap pemain
        """
        info = f"""
        Nama       : {self.__name}
        Rating     : {self.__rating:.0f}
        Poin       : {self.__points:.1f}
        Menang     : {self.__wins}
        Seri       : {self.__draws}
        Kalah      : {self.__losses}
        Total Main : {self.get_total_matches()}
        Win Rate   : {self.get_win_rate():.1f}%
        """
        return info
    
    def __str__(self):
        """String representation untuk print"""
        return f"{self.__name} (Rating: {self.__rating:.0f}, Poin: {self.__points:.1f})"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Player(name='{self.__name}', rating={self.__rating}, points={self.__points})"
    
    def to_dict(self):
        """
        Konversi object ke dictionary (untuk save ke JSON)
        """
        return {
            'name': self.__name,
            'rating': self.__rating,
            'points': self.__points,
            'wins': self.__wins,
            'draws': self.__draws,
            'losses': self.__losses,
            'match_history': self.__match_history
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Buat Player object dari dictionary (untuk load dari JSON)
        """
        player = cls(data['name'], data['rating'])
        player.set_points(data['points'])
        player._Player__wins = data['wins']
        player._Player__draws = data['draws']
        player._Player__losses = data['losses']
        player._Player__match_history = data['match_history']
        return player