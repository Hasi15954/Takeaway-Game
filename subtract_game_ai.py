"""
Subtract-a-Number / Takeaway Game with Minimax AI
Start with 21, players can subtract 1, 2, or 3
First to reach 0 wins
"""

import math
from typing import List, Tuple, Optional

class SubtractGame:
    def __init__(self, starting_number: int = 21):
        self.starting_number = starting_number
        self.current_number = starting_number
        self.valid_moves = [1, 2, 3]
        
    def reset(self):
        """Reset the game to starting position"""
        self.current_number = self.starting_number
        
    def get_valid_moves(self, state: int) -> List[int]:
        """Get list of valid moves from current state"""
        return [move for move in self.valid_moves if move <= state]
    
    def make_move(self, move: int) -> bool:
        """Make a move and return True if valid, False otherwise"""
        if move in self.get_valid_moves(self.current_number):
            self.current_number -= move
            return True
        return False
    
    def is_terminal(self, state: int) -> bool:
        """Check if the game is over"""
        return state == 0
    
    def is_win(self, state: int) -> bool:
        """Check if reaching this state means the current player wins"""
        return state == 0


class MinimaxAI:
    def __init__(self, game: SubtractGame):
        self.game = game
        self.transposition_table = {}  # Cache for memoization
        
    def minimax(self, state: int, is_maximizing: bool, depth: int = 0) -> Tuple[int, Optional[int]]:
        """
        Minimax algorithm with memoization
        Returns: (score, best_move)
        Score: 1 if maximizing player wins, -1 if minimizing player wins
        """
        
        # Check transposition table
        if (state, is_maximizing) in self.transposition_table:
            return self.transposition_table[(state, is_maximizing)]
        
        # Terminal state - current player just won
        if self.game.is_terminal(state):
            # If we reached 0, the player who just moved wins
            # So we return the opposite of what we're maximizing
            score = -1 if is_maximizing else 1
            result = (score, None)
            self.transposition_table[(state, is_maximizing)] = result
            return result
        
        valid_moves = self.game.get_valid_moves(state)
        
        # No valid moves means current player loses
        if not valid_moves:
            score = -1 if is_maximizing else 1
            result = (score, None)
            self.transposition_table[(state, is_maximizing)] = result
            return result
        
        if is_maximizing:
            max_score = -math.inf
            best_move = None
            
            for move in valid_moves:
                new_state = state - move
                score, _ = self.minimax(new_state, False, depth + 1)
                
                if score > max_score:
                    max_score = score
                    best_move = move
            
            result = (max_score, best_move)
        else:
            min_score = math.inf
            best_move = None
            
            for move in valid_moves:
                new_state = state - move
                score, _ = self.minimax(new_state, True, depth + 1)
                
                if score < min_score:
                    min_score = score
                    best_move = move
            
            result = (min_score, best_move)
        
        self.transposition_table[(state, is_maximizing)] = result
        return result
    
    def get_best_move(self, state: int) -> int:
        """Get the best move for the AI (maximizing player)"""
        score, move = self.minimax(state, True)
        return move
    
    def analyze_position(self, state: int) -> str:
        """Analyze the current position and return insight"""
        score, best_move = self.minimax(state, True)
        
        if score > 0:
            return f"Winning position! Best move: {best_move}"
        elif score < 0:
            return f"Losing position. Best defensive move: {best_move}"
        else:
            return f"Neutral position. Best move: {best_move}"


class GameController:
    def __init__(self, starting_number: int = 21):
        self.game = SubtractGame(starting_number)
        self.ai = MinimaxAI(self.game)
        
    def print_state(self):
        """Print the current game state"""
        print(f"\nCurrent number: {self.game.current_number}")
        print("=" * 40)
        
    def print_moves(self):
        """Print available moves"""
        moves = self.game.get_valid_moves(self.game.current_number)
        print(f"Valid moves: {moves}")
        
    def human_turn(self) -> bool:
        """Handle human player's turn"""
        self.print_moves()
        
        while True:
            try:
                move = int(input("Your move (subtract 1, 2, or 3): "))
                if self.game.make_move(move):
                    print(f"You subtract {move}")
                    return True
                else:
                    print("Invalid move! Try again.")
            except ValueError:
                print("Please enter a number.")
            except KeyboardInterrupt:
                print("\nGame interrupted.")
                return False
                
    def ai_turn(self):
        """Handle AI's turn"""
        # Use minimax for optimal play
        best_move = self.ai.get_best_move(self.game.current_number)
        
        # Show AI's thinking
        analysis = self.ai.analyze_position(self.game.current_number)
        print(f"AI thinking... {analysis}")
        
        if best_move:
            self.game.make_move(best_move)
            print(f"AI subtracts {best_move}")
            
    def play_game(self, ai_first: bool = False):
        """Play a complete game"""
        print("\n" + "=" * 40)
        print("SUBTRACT-A-NUMBER GAME")
        print("=" * 40)
        print(f"Starting with {self.game.starting_number}")
        print("Players take turns subtracting 1, 2, or 3")
        print("First to reach 0 wins!")
        print("AI Mode: OPTIMAL (Minimax Algorithm)")
        print("=" * 40)
        
        # Determine turn order
        human_turn = not ai_first
        
        while not self.game.is_terminal(self.game.current_number):
            self.print_state()
            
            if human_turn:
                if not self.human_turn():
                    return  # Game interrupted
                    
                if self.game.is_terminal(self.game.current_number):
                    print("\n🎉 Congratulations! You win!")
                    break
            else:
                self.ai_turn()
                
                if self.game.is_terminal(self.game.current_number):
                    print("\n🤖 AI wins! Better luck next time!")
                    break
                    
            human_turn = not human_turn
            
    def analyze_game(self):
        """Analyze the entire game tree"""
        print("\n" + "=" * 40)
        print("GAME ANALYSIS")
        print("=" * 40)
        
        # Analyze winning/losing positions
        winning_positions = []
        losing_positions = []
        
        for state in range(self.game.starting_number + 1):
            score, _ = self.ai.minimax(state, True)
            if score > 0:
                winning_positions.append(state)
            else:
                losing_positions.append(state)
                
        print(f"Winning positions: {winning_positions[:10]}...")
        print(f"Losing positions: {losing_positions[:10]}...")
        
        # Mathematical pattern
        print("\n📊 Mathematical Insight:")
        print("Notice that losing positions are multiples of 4 (0, 4, 8, 12, 16, 20...)")
        print("This is because with moves {1,2,3}, you can always force your opponent")
        print("to a multiple of 4 if you're not on one yourself!")
        
        # Starting position analysis
        print(f"\nStarting position ({self.game.starting_number}):")
        print(self.ai.analyze_position(self.game.starting_number))


def main():
    """Main game loop"""
    while True:
        print("\n" + "=" * 40)
        print("SUBTRACT-A-NUMBER AI GAME")
        print("=" * 40)
        print("1. Play against AI")
        print("2. Let AI go first")
        print("3. Analyze game strategy")
        print("4. Change starting number")
        print("5. Quit")
        
        try:
            choice = input("\nSelect option (1-5): ").strip()
            
            if choice == "1":
                controller = GameController()
                controller.play_game(ai_first=False)
                
            elif choice == "2":
                controller = GameController()
                controller.play_game(ai_first=True)
                
            elif choice == "3":
                controller = GameController()
                controller.analyze_game()
                
            elif choice == "4":
                try:
                    num = int(input("Enter starting number (recommended: 10-50): "))
                    if 1 <= num <= 100:
                        controller = GameController(num)
                        controller.play_game(ai_first=False)
                    else:
                        print("Please enter a number between 1 and 100")
                except ValueError:
                    print("Invalid input")
                    
            elif choice == "5":
                print("Thanks for playing!")
                break
                
            else:
                print("Invalid choice. Please try again.")
                
        except KeyboardInterrupt:
            print("\n\nThanks for playing!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()