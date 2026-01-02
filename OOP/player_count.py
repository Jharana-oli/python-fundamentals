class Player:
    player_count = 0  
    def __init__(self, name, level):
        self.name = name
        self.level = level
        Player.player_count += 1  
p1 = Player("Jharana", 5)
p2 = Player("Kyurisha", 7)
print(f"Total players: {Player.player_count}")
print(f"{p1.name} - Level {p1.level}")
print(f"{p2.name} - Level {p2.level}")
