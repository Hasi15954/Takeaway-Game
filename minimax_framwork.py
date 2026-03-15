"""
Minimax Framework - Easily Adaptable to Different Games
Shows how to modify the algorithm for various game rules
"""

from abc import ABC, abstractmethod
from typing import List, Tuple, Optional

class Game(ABC):
    """Abstract base class for two-player zero-sum games"""
    
    @abstractmethod
    def get_valid_moves(self, state) -> List:
        """Return list of valid moves from current state"""
        pass
    
    @abstractmethod
    def apply_move(self, state, move):
        """Apply a move and return the new state"""
        pass
    
    @abstractmethod
    def is_terminal(self, state) -> bool:
        """Check if the game has ended"""
        pass
    
    @abstractmethod
    def evaluate(self, state, maximizing_player: bool) -> float:
        """Evaluate terminal state (who won?)"""
        pass


class MinimaxSolver:
    """Generic minimax solver that works with any Game implementation"""
    
    def __init__(self, game: Game, use_cache: bool = True):
        self.game = game
        self.cache = {} if use_cache else None
        
    def solve(self, state, is_maximizing: bool, depth: int = 0) -> Tuple[float, Optional[any]]:
        """
        Generic minimax algorithm
        Returns: (score, best_move)
        """
        # Check cache
        if self.cache is not None:
            key = (str(state), is_maximizing)
            if key in self.cache:
                return self.cache[key]
        
        # Terminal state?
        if self.game.is_terminal(state):
            score = self.game.evaluate(state, is_maximizing)
            result = (score, None)
            if self.cache is not None:
                self.cache[(str(state), is_maximizing)] = result
            return result
        
        # Get valid moves
        valid_moves = self.game.get_valid_moves(state)
        
        if not valid_moves:
            # No moves available - handle based on game rules
            score = -1 if is_maximizing else 1
            result = (score, None)
            if self.cache is not None:
                self.cache[(str(state), is_maximizing)] = result
            return result
        
        # Minimax logic
        if is_maximizing:
            best_score = float('-inf')
            best_move = None
            
            for move in valid_moves:
                new_state = self.game.apply_move(state, move)
                score, _ = self.solve(new_state, False, depth + 1)
                
                if score > best_score:
                    best_score = score
                    best_move = move
        else:
            best_score = float('inf')
            best_move = None
            
            for move in valid_moves:
                new_state = self.game.apply_move(state, move)
                score, _ = self.solve(new_state, True, depth + 1)
                
                if score < best_score:
                    best_score = score
                    best_move = move
        
        result = (best_score, best_move)
        if self.cache is not None:
            self.cache[(str(state), is_maximizing)] = result
        return result


# GAME IMPLEMENTATION 1: Original Subtract-a-Number
class SubtractGame(Game):
    """Original game: subtract 1, 2, or 3, first to 0 wins"""
    
    def __init__(self, valid_moves: List[int] = [1, 2, 3]):
        self.valid_moves = valid_moves
        
    def get_valid_moves(self, state: int) -> List[int]:
        return [m for m in self.valid_moves if m <= state]
    
    def apply_move(self, state: int, move: int) -> int:
        return state - move
    
    def is_terminal(self, state: int) -> bool:
        return state == 0
    
    def evaluate(self, state: int, maximizing_player: bool) -> float:
        # If we reached 0, the player who just moved wins
        # So the current player (whose turn it would be) loses
        return -1 if maximizing_player else 1


# GAME IMPLEMENTATION 2: Race to Target
class RaceToTargetGame(Game):
    """Add 1, 2, or 3, first to reach target wins"""
    
    def __init__(self, target: int = 21, valid_moves: List[int] = [1, 2, 3]):
        self.target = target
        self.valid_moves = valid_moves
        
    def get_valid_moves(self, state: int) -> List[int]:
        # Can't go over the target
        return [m for m in self.valid_moves if state + m <= self.target]
    
    def apply_move(self, state: int, move: int) -> int:
        return state + move
    
    def is_terminal(self, state: int) -> bool:
        return state == self.target
    
    def evaluate(self, state: int, maximizing_player: bool) -> float:
        # Reached target means previous player won
        return -1 if maximizing_player else 1


# GAME IMPLEMENTATION 3: Nim Variant
class NimVariant(Game):
    """Multiple piles, can take from one pile, last to move wins"""
    
    def __init__(self, max_take: int = 3):
        self.max_take = max_take
        
    def get_valid_moves(self, state: Tuple[int, ...]) -> List[Tuple[int, int]]:
        """Returns list of (pile_index, amount) tuples"""
        moves = []
        for i, pile in enumerate(state):
            for amount in range(1, min(self.max_take, pile) + 1):
                moves.append((i, amount))
        return moves
    
    def apply_move(self, state: Tuple[int, ...], move: Tuple[int, int]) -> Tuple[int, ...]:
        pile_idx, amount = move
        new_state = list(state)
        new_state[pile_idx] -= amount
        return tuple(new_state)
    
    def is_terminal(self, state: Tuple[int, ...]) -> bool:
        return all(pile == 0 for pile in state)
    
    def evaluate(self, state: Tuple[int, ...], maximizing_player: bool) -> float:
        # Last to move wins (normal play)
        return -1 if maximizing_player else 1


# GAME IMPLEMENTATION 4: Custom Rules Game
class CustomRulesGame(Game):
    """Flexible game with customizable rules"""
    
    def __init__(self, 
                 start_state=21,
                 valid_moves=[1, 2, 3],
                 win_condition="reach_zero",  # or "reach_target", "avoid_zero"
                 target=0):
        self.start_state = start_state
        self.valid_moves_list = valid_moves
        self.win_condition = win_condition
        self.target = target
        
    def get_valid_moves(self, state: int) -> List[int]:
        if self.win_condition == "reach_zero" or self.win_condition == "avoid_zero":
            return [m for m in self.valid_moves_list if m <= state]
        elif self.win_condition == "reach_target":
            return [m for m in self.valid_moves_list 
                   if state + m <= self.target]
        return []
    
    def apply_move(self, state: int, move: int) -> int:
        if self.win_condition == "reach_target":
            return state + move
        else:
            return state - move
    
    def is_terminal(self, state: int) -> bool:
        if self.win_condition == "reach_zero":
            return state == 0
        elif self.win_condition == "reach_target":
            return state == self.target
        elif self.win_condition == "avoid_zero":
            return state == 0
        return False
    
    def evaluate(self, state: int, maximizing_player: bool) -> float:
        if self.win_condition == "avoid_zero":
            # Reaching zero means you lose
            return 1 if maximizing_player else -1
        else:
            # Standard: reaching target means previous player wins
            return -1 if maximizing_player else 1


def test_game_variant(game: Game, start_state, name: str):
    """Test any game implementation"""
    print(f"\n{'='*50}")
    print(f"Testing: {name}")
    print(f"{'='*50}")
    
    solver = MinimaxSolver(game)
    
    # Analyze several positions
    if isinstance(start_state, int):
        # Single number games
        for state in range(min(10, start_state), start_state + 1):
            score, best_move = solver.solve(state, True)
            result = "WIN" if score > 0 else "LOSE"
            print(f"State {state}: Best move = {best_move}, Result = {result}")
    else:
        # Multi-pile games (like Nim)
        score, best_move = solver.solve(start_state, True)
        result = "WIN" if score > 0 else "LOSE"
        print(f"State {start_state}: Best move = {best_move}, Result = {result}")


def interactive_play(game: Game, start_state, game_name: str):
    """Play any game interactively against the AI"""
    print(f"\n{'='*50}")
    print(f"Playing: {game_name}")
    print(f"{'='*50}")
    
    solver = MinimaxSolver(game)
    current_state = start_state
    human_turn = True
    
    while not game.is_terminal(current_state):
        print(f"\nCurrent state: {current_state}")
        
        if human_turn:
            valid_moves = game.get_valid_moves(current_state)
            print(f"Valid moves: {valid_moves}")
            
            # Get human input
            if isinstance(valid_moves[0], tuple):
                # Complex move format
                pile = int(input("Which pile? "))
                amount = int(input("How many? "))
                move = (pile, amount)
            else:
                # Simple number move
                move = int(input("Your move: "))
            
            if move in valid_moves:
                current_state = game.apply_move(current_state, move)
            else:
                print("Invalid move!")
                continue
        else:
            # AI turn
            print("AI is thinking...")
            score, best_move = solver.solve(current_state, True)
            print(f"AI plays: {best_move}")
            current_state = game.apply_move(current_state, best_move)
        
        human_turn = not human_turn
    
    # Game over
    if human_turn:
        print("\n🤖 AI wins!")
    else:
        print("\n🎉 You win!")


def main():
    print("=" * 60)
    print("MINIMAX FRAMEWORK - MULTIPLE GAME VARIANTS")
    print("=" * 60)
    
    # Test different game variants
    print("\n1. ORIGINAL SUBTRACT GAME")
    game1 = SubtractGame([1, 2, 3])
    test_game_variant(game1, 10, "Subtract 1,2,3 - First to 0 wins")
    
    print("\n2. DIFFERENT MOVES ALLOWED")
    game2 = SubtractGame([1, 3, 4])  # Can't subtract 2!
    test_game_variant(game2, 10, "Subtract 1,3,4 - First to 0 wins")
    
    print("\n3. RACE TO TARGET")
    game3 = RaceToTargetGame(target=20, valid_moves=[1, 2, 3])
    test_game_variant(game3, 15, "Add 1,2,3 - First to 20 wins")
    
    print("\n4. AVOID ZERO (MISÈRE)")
    game4 = CustomRulesGame(
        start_state=10,
        valid_moves=[1, 2, 3],
        win_condition="avoid_zero"
    )
    test_game_variant(game4, 10, "Subtract 1,2,3 - Reaching 0 loses!")
    
    print("\n5. NIM VARIANT")
    game5 = NimVariant(max_take=3)
    test_game_variant(game5, (3, 4, 5), "Nim with max take of 3")
    
    # Offer interactive play
    print("\n" + "=" * 60)
    print("Would you like to play one of these games?")
    print("1. Original Subtract Game")
    print("2. Race to 20")
    print("3. Avoid Zero (Misère)")
    print("4. Exit")
    
    choice = input("\nSelect (1-4): ")
    
    if choice == "1":
        interactive_play(SubtractGame(), 21, "Subtract Game")
    elif choice == "2":
        interactive_play(RaceToTargetGame(20), 0, "Race to 20")
    elif choice == "3":
        interactive_play(CustomRulesGame(win_condition="avoid_zero"), 10, "Avoid Zero")


if __name__ == "__main__":
    main()