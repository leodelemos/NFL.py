class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition

class NFLTeam:
    def __init__(self, teamName, players):
        self.teamName = teamName
        self.players = players

    def displayTeam(self):
        print(f"Team: {self.teamName}")
        print("\nPlayers:")

        for player in self.players:
            print(f"{player.playerName} - {player.playerPosition}")

def main():
    player1 = Player("Joe Montana", "QB")
    player2 = Player("Barry Sanders", "RB")
    player3 = Player("Jerry Rice", "WR")
    player4 = Player("Graham Gano", "K")

    playerList = [player1, player2, player3, player4]

    team = NFLTeam("Smashmouth Football Team", playerList)
    team.displayTeam()

main()