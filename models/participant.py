from abc import ABC, abstractmethod


class Participant(ABC):
    @abstractmethod
    def calculate_score(self):

        pass
    @abstractmethod
    def display_info(self):
        """
        Method abstract untuk menampilkan info peserta
        Harus diimplementasikan oleh child class
        """
        pass
    
    @abstractmethod
    def get_name(self):
        """
        Method abstract untuk mendapatkan nama
        """
        pass
    
    @abstractmethod
    def get_rating(self):
        """
        Method abstract untuk mendapatkan rating
        """
        pass