# models/match.py
"""
Class Match
Modul 1: Variabel, Tipe Data
Modul 5: Class, Constructor
"""

from datetime import datetime


class Match:
    """
    Class untuk merepresentasikan satu pertandingan catur
    """
    
    # Class variable - valid results
    VALID_RESULTS = ['white_win', 'black_win', 'draw']
    
    def __init__(self, white_player, black_player, result=None):
        """
        Constructor untuk Match
        
        Args:
            white_player (Player): Pemain yang main white
            black_player (Player): Pemain yang main black
            result (str): Hasil pertandingan (white_win/black_win/draw)
        """
        self.__white_player = white_player
        self.__black_player = black_player
        self.__result = result
        self.__timestamp = datetime.now()
        self.__round_number = None
    
    # GETTER METHODS
    def get_white_player(self):
        """Ambil pemain white"""
        return self.__white_player
    
    def get_black_player(self):
        """Ambil pemain black"""
        return self.__black_player
    
    def get_result(self):
        """Ambil hasil pertandingan"""
        return self.__result
    
    def get_timestamp(self):
        """Ambil waktu pertandingan"""
        return self.__timestamp
    
    def get_round_number(self):
        """Ambil nomor ronde"""
        return self.__round_number
    
    # SETTER METHODS
    def set_result(self, result):
        """
        Set hasil pertandingan dengan validasi
        """
        if result in self.VALID_RESULTS:
            self.__result = result
        else:
            raise ValueError(f"Result harus salah satu dari: {', '.join(self.VALID_RESULTS)}")
    
    def set_round_number(self, round_num):
        """Set nomor ronde"""
        if round_num > 0:
            self.__round_number = round_num
        else:
            raise ValueError("Nomor ronde harus positif!")
    
    # BUSINESS METHODS
    def is_finished(self):
        """Cek apakah pertandingan sudah selesai"""
        return self.__result is not None
    
    def get_winner(self):
        """
        Ambil pemenang pertandingan
        Returns None jika draw atau belum selesai
        """
        if self.__result == 'white_win':
            return self.__white_player
        elif self.__result == 'black_win':
            return self.__black_player
        else:
            return None  # Draw atau belum selesai
    
    def get_loser(self):
        """
        Ambil yang kalah
        Returns None jika draw atau belum selesai
        """
        if self.__result == 'white_win':
            return self.__black_player
        elif self.__result == 'black_win':
            return self.__white_player
        else:
            return None
    
    def is_draw(self):
        """Cek apakah pertandingan seri"""
        return self.__result == 'draw'
    
    def get_match_summary(self):
        """Buat ringkasan pertandingan"""
        white_name = self.__white_player.get_name()
        black_name = self.__black_player.get_name()
        
        if not self.is_finished():
            return f"{white_name} vs {black_name} - Belum selesai"
        
        if self.__result == 'white_win':
            result_text = f"{white_name} MENANG"
        elif self.__result == 'black_win':
            result_text = f"{black_name} MENANG"
        else:
            result_text = "SERI"
        
        return f"{white_name} (White) vs {black_name} (Black) - {result_text}"
    
    def __str__(self):
        """String representation"""
        return self.get_match_summary()
    
    def __repr__(self):
        """Developer-friendly representation"""
        white = self.__white_player.get_name()
        black = self.__black_player.get_name()
        return f"Match(white='{white}', black='{black}', result='{self.__result}')"
    
    def to_dict(self):
        """Konversi ke dictionary untuk save"""
        return {
            'white_player': self.__white_player.get_name(),
            'black_player': self.__black_player.get_name(),
            'result': self.__result,
            'timestamp': self.__timestamp.isoformat(),
            'round_number': self.__round_number
        }
    
    @classmethod
    def from_dict(cls, data, players_dict):
        """
        Buat Match dari dictionary
        
        Args:
            data (dict): Data match
            players_dict (dict): Dictionary nama -> Player object
        """
        white = players_dict[data['white_player']]
        black = players_dict[data['black_player']]
        match = cls(white, black, data['result'])
        match._Match__timestamp = datetime.fromisoformat(data['timestamp'])
        match._Match__round_number = data.get('round_number')
        return match