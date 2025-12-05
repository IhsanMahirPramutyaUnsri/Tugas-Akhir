def validate_name(name):
    if not name or name.strip() == "":
        return (False, "Nama tidak boleh kosong!")
    
    if len(name.strip()) < 3:
        return (False, "Nama minimal 3 karakter!")
    
    if len(name.strip()) > 50:
        return (False, "Nama maksimal 50 karakter!")
    
    return (True, "")


def validate_rating(rating):

    try:
        rating_value = float(rating)
    except (ValueError, TypeError):
        return (False, "Rating harus berupa angka!", None)
    
    if rating_value < 0:
        return (False, "Rating tidak boleh negatif!", None)
    
    if rating_value > 3500:
        return (False, "Rating terlalu tinggi! (Maksimal 3500)", None)
    
    if rating_value < 800:
        warning = "Warning: Rating sangat rendah"
    elif rating_value > 2800:
        warning = "Warning: Rating sangat tinggi (level Super GM)"
    else:
        warning = ""
    
    return (True, warning, rating_value)


def validate_result(result):
    """
    Validasi hasil pertandingan
    
    Args:
        result (str): Hasil pertandingan
    
    Returns:
        tuple: (is_valid, error_message)
    
    MODUL 2: Pengkondisian
    """
    valid_results = ['white_win', 'black_win', 'draw']
    
    # MODUL 2: IF - cek apakah result kosong
    if not result:
        return (False, "Hasil pertandingan harus dipilih!")
    
    # MODUL 2: IF - cek apakah result valid
    if result not in valid_results:
        return (False, f"Hasil harus salah satu dari: {', '.join(valid_results)}")
    
    return (True, "")


def validate_players_different(player1_name, player2_name):
    """
    Validasi bahwa dua pemain berbeda
    
    Args:
        player1_name (str): Nama pemain 1
        player2_name (str): Nama pemain 2
    
    Returns:
        tuple: (is_valid, error_message)
    
    MODUL 2: Pengkondisian
    """
    # MODUL 2: IF - cek apakah ada yang kosong
    if not player1_name or not player2_name:
        return (False, "Kedua pemain harus dipilih!")
    
    # MODUL 2: IF - cek apakah nama sama
    if player1_name.strip().lower() == player2_name.strip().lower():
        return (False, "Pemain tidak boleh bermain melawan dirinya sendiri!")
    
    return (True, "")


def validate_title(title):
    """
    MODUL 2: Pengkondisian
    """
    valid_titles = ['GM', 'IM', 'FM', 'CM', 'NM', 'WGM', 'WIM', 'WFM']
    
    if not title:
        return (False, "Gelar tidak boleh kosong!")
    
    title = title.upper().strip()
    
    if title not in valid_titles:
        return (False, f"Gelar harus salah satu dari: {', '.join(valid_titles)}")
    
    return (True, "")


def validate_minimum_players(players_count, minimum=2):
    if players_count < minimum:
        return (False, f"Minimal {minimum} pemain diperlukan! (Saat ini: {players_count})")
    elif players_count == minimum:
        return (True, f"Warning: Hanya ada {minimum} pemain")
    else:
        return (True, "")


def validate_round_number(round_num):
    try:
        round_value = int(round_num)
    except (ValueError, TypeError):
        return (False, "Nomor ronde harus berupa angka!", None)
    
    if round_value <= 0:
        return (False, "Nomor ronde harus lebih dari 0!", None)
    
    if round_value > 20:
        return (False, "Nomor ronde terlalu besar! (Maksimal 20)", None)
    
    return (True, "", round_value)


def validate_input_not_empty(value, field_name="Field"):
    if not value or (isinstance(value, str) and value.strip() == ""):
        return (False, f"{field_name} tidak boleh kosong!")
    else:
        return (True, "")


def validate_player_exists(player_name, players_list):
    if not player_name:
        return (False, "Nama pemain tidak boleh kosong!", None)
    for player in players_list:
        if player.get_name().lower() == player_name.lower():
            return (True, "", player)
    
    return (False, f"Pemain '{player_name}' tidak ditemukan!", None)


def validate_file_path(file_path):
    import os
    
    if not file_path:
        return (False, "Path file tidak boleh kosong!")
    
    if not file_path.endswith('.json'):
        return (False, "File harus berformat JSON (.json)!")
    
    directory = os.path.dirname(file_path)

    if directory and not os.path.exists(directory):
        return (False, f"Direktori tidak ditemukan: {directory}")
    else:
        return (True, "")

def test_validators():

    print("\n" + "="*60)
    print("TESTING VALIDATORS")
    print("="*60)
    
    print("\n1. Test validate_name:")
    test_names = ["Ahmad", "A", "", "12345", "X" * 60]
    for name in test_names:
        is_valid, msg = validate_name(name)
        status = "✅ VALID" if is_valid else "❌ INVALID"
        print(f"   {status}: '{name}' - {msg}")
    
    print("\n2. Test validate_rating:")
    test_ratings = [1500, "2000", "-100", "abc", 5000]
    for rating in test_ratings:
        is_valid, msg, value = validate_rating(rating)
        status = "✅ VALID" if is_valid else "❌ INVALID"
        print(f"   {status}: {rating} - {msg}")
   
    print("\n3. Test validate_result:")
    test_results = ["white_win", "black_win", "draw", "invalid", ""]
    for result in test_results:
        is_valid, msg = validate_result(result)
        status = "✅ VALID" if is_valid else "❌ INVALID"
        print(f"   {status}: '{result}' - {msg}")
    

    print("\n4. Test validate_players_different:")
    test_pairs = [("Ahmad", "Budi"), ("Ahmad", "ahmad"), ("", "Budi")]
    for p1, p2 in test_pairs:
        is_valid, msg = validate_players_different(p1, p2)
        status = "✅ VALID" if is_valid else "❌ INVALID"
        print(f"   {status}: '{p1}' vs '{p2}' - {msg}")

if __name__ == "__main__":
    test_validators()