# models/titled_player.py
"""
Class TitledPlayer (Inheritance)
Modul 5: Inheritance
Modul 6: Polymorphism (method overriding)
"""

from .player import Player


class TitledPlayer(Player):
    """
    Class untuk pemain dengan gelar/title
    Inheritance dari class Player
    
    Title: GM (Grandmaster), IM (International Master), 
           FM (FIDE Master), CM (Candidate Master)
    """
    
    # Class variable (konstanta)
    VALID_TITLES = ['GM', 'IM', 'FM', 'CM', 'NM', 'WGM', 'WIM', 'WFM']
    
    def __init__(self, name, rating, title):
        """
        Constructor dengan inheritance
        
        Args:
            name (str): Nama pemain
            rating (float): Rating ELO
            title (str): Gelar catur (GM, IM, FM, CM, dll)
        """
        # Call parent constructor (Modul 5 - Inheritance)
        super().__init__(name, rating)
        
        # Attribute tambahan
        if title.upper() in self.VALID_TITLES:
            self.__title = title.upper()
        else:
            raise ValueError(f"Title harus salah satu dari: {', '.join(self.VALID_TITLES)}")
    
    # GETTER & SETTER untuk title
    def get_title(self):
        """Ambil gelar pemain"""
        return self.__title
    
    def set_title(self, title):
        """Set gelar pemain"""
        if title.upper() in self.VALID_TITLES:
            self.__title = title.upper()
        else:
            raise ValueError(f"Title tidak valid: {title}")
    
    # POLYMORPHISM - Method Overriding (Modul 6)
    def get_name(self):
        """
        Override method get_name dari parent
        Menambahkan title di depan nama
        """
        parent_name = super().get_name()
        return f"{self.__title} {parent_name}"
    
    def display_info(self):
        """
        Override method display_info dari parent
        Menampilkan info dengan tambahan title
        """
        parent_info = super().display_info()
        title_info = f"\nGelar      : {self.__title}"
        return parent_info + title_info
    
    def __str__(self):
        """Override __str__ untuk include title"""
        return f"{self.__title} {super().get_name()} (Rating: {super().get_rating():.0f}, Poin: {super().get_points():.1f})"
    
    def __repr__(self):
        """Override __repr__"""
        return f"TitledPlayer(name='{super().get_name()}', rating={super().get_rating()}, title='{self.__title}')"
    
    def to_dict(self):
        """Override to_dict untuk include title"""
        data = super().to_dict()
        data['title'] = self.__title
        data['is_titled'] = True
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Buat TitledPlayer dari dictionary"""
        player = cls(data['name'], data['rating'], data['title'])
        player.set_points(data['points'])
        player._Player__wins = data['wins']
        player._Player__draws = data['draws']
        player._Player__losses = data['losses']
        player._Player__match_history = data['match_history']
        return player
    
    def get_title_description(self):
        """Deskripsi lengkap gelar"""
        descriptions = {
            'GM': 'Grandmaster - Gelar tertinggi dalam catur',
            'IM': 'International Master - Gelar master internasional',
            'FM': 'FIDE Master - Gelar master FIDE',
            'CM': 'Candidate Master - Calon master',
            'NM': 'National Master - Master nasional',
            'WGM': 'Woman Grandmaster - Grandmaster wanita',
            'WIM': 'Woman International Master - IM wanita',
            'WFM': 'Woman FIDE Master - FM wanita'
        }
        return descriptions.get(self.__title, 'Tidak ada deskripsi')