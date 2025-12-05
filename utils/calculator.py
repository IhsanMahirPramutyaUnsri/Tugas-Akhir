def calculate_elo_change(rating_a, rating_b, result, k_factor=32):

    expected_a = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    
    change = k_factor * (result - expected_a)
    
    return change


def update_player_rating(player, opponent, result):

    if result == 'win':
        score = 1.0
    elif result == 'draw':
        score = 0.5
    elif result == 'loss':
        score = 0.0
    else:
        raise ValueError("Result harus 'win', 'draw', atau 'loss'")
    
    rating_change = calculate_elo_change(
        player.get_rating(),
        opponent.get_rating(),
        score
    )

    new_rating = player.get_rating() + rating_change
    player.set_rating(new_rating)
    
    return rating_change


def calculate_match_result(result, player_white, player_black):
    if result == "white_win":
        # White menang
        player_white.add_win()
        player_black.add_loss()
        
        # Update rating
        update_player_rating(player_white, player_black, 'win')
        update_player_rating(player_black, player_white, 'loss')
        
        # Update history
        player_white.add_match_to_history(player_black.get_name(), 'win', 'white')
        player_black.add_match_to_history(player_white.get_name(), 'loss', 'black')
        
    elif result == "black_win":
        player_black.add_win()
        player_white.add_loss()
        
        update_player_rating(player_black, player_white, 'win')
        update_player_rating(player_white, player_black, 'loss')

        player_black.add_match_to_history(player_white.get_name(), 'win', 'black')
        player_white.add_match_to_history(player_black.get_name(), 'loss', 'white')
        
    elif result == "draw":
        player_white.add_draw()
        player_black.add_draw()
        
        update_player_rating(player_white, player_black, 'draw')
        update_player_rating(player_black, player_white, 'draw')
        
        player_white.add_match_to_history(player_black.get_name(), 'draw', 'white')
        player_black.add_match_to_history(player_white.get_name(), 'draw', 'black')
    
    else:
        raise ValueError("Result tidak valid!")


def sort_standings(players):
    sorted_players = sorted(
        players,
        key=lambda p: (-p.get_points(), -p.get_rating())
    )
    
    return sorted_players


def get_top_players(players, n=5):
    sorted_players = sort_standings(players)
    
    top_players = []
    count = 0
    
    for player in sorted_players:
        if count >= n:
            break
        top_players.append(player)
        count += 1
    
    return top_players


def calculate_tournament_statistics(players):
    total_players = len(players)
    total_matches = 0
    total_points = 0.0
    highest_rating = 0.0
    lowest_rating = float('inf')
    highest_points = 0.0
    
    for player in players:
        total_matches += player.get_total_matches()
        total_points += player.get_points()
        
        if player.get_rating() > highest_rating:
            highest_rating = player.get_rating()
            highest_rated_player = player.get_name()
        
        if player.get_rating() < lowest_rating:
            lowest_rating = player.get_rating()
        
        if player.get_points() > highest_points:
            highest_points = player.get_points()
            leading_player = player.get_name()
    
    total_matches = total_matches // 2
    
    avg_rating = sum(p.get_rating() for p in players) / total_players if total_players > 0 else 0
    avg_points = total_points / total_players if total_players > 0 else 0
    
    statistics = {
        'total_players': total_players,
        'total_matches': total_matches,
        'average_rating': avg_rating,
        'average_points': avg_points,
        'highest_rating': highest_rating,
        'highest_rated_player': highest_rated_player,
        'lowest_rating': lowest_rating,
        'highest_points': highest_points,
        'leading_player': leading_player
    }
    return statistics


def generate_pairing(players):
    sorted_players = sort_standings(players)
    
    pairings = []
    paired = set()
    
    i = 0
    while i < len(sorted_players):
        if sorted_players[i] in paired:
            i += 1
            continue
        
        j = i + 1
        while j < len(sorted_players):
            if sorted_players[j] not in paired:
                # Pair ditemukan
                pairings.append((sorted_players[i], sorted_players[j]))
                paired.add(sorted_players[i])
                paired.add(sorted_players[j])
                break
            j += 1
        
        i += 1
    
    return pairings


def display_standings(players):
    sorted_players = sort_standings(players)
    
    print("\n" + "="*80)
    print(f"{'Pos':<5} {'Nama':<25} {'Rating':<10} {'Poin':<8} {'W':<5} {'D':<5} {'L':<5}")
    print("="*80)
    
    for position, player in enumerate(sorted_players, start=1):
        name = player.get_name()
        rating = player.get_rating()
        points = player.get_points()
        wins = player.get_wins()
        draws = player.get_draws()
        losses = player.get_losses()
        
        print(f"{position:<5} {name:<25} {rating:<10.0f} {points:<8.1f} {wins:<5} {draws:<5} {losses:<5}")
    
    print("="*80 + "\n")