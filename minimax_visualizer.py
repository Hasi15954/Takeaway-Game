"""
Simplified Minimax Visualization for Subtract-a-Number Game
Shows the game tree and minimax decision-making process
"""

class SimpleMinimaxVisualizer:
    def __init__(self, max_number: int = 10):
        self.max_number = max_number
        self.valid_moves = [1, 2, 3]
        
    def minimax_with_tree(self, state: int, is_max_turn: bool, depth: int = 0) -> tuple:
        """
        Minimax with visualization of the decision tree
        Returns: (score, best_move, explanation)
        """
        indent = "  " * depth
        player = "MAX" if is_max_turn else "MIN"
        
        print(f"{indent}[{player}] State: {state}")
        
        # Terminal state - current player wins
        if state == 0:
            score = 1 if not is_max_turn else -1  # Previous player won
            print(f"{indent}  └─ Terminal! Previous player wins. Score: {score}")
            return (score, None, "Terminal state reached")
        
        # Get valid moves
        valid_moves = [m for m in self.valid_moves if m <= state]
        
        if not valid_moves:
            score = -1 if is_max_turn else 1
            print(f"{indent}  └─ No moves! Current player loses. Score: {score}")
            return (score, None, "No valid moves")
        
        print(f"{indent}  ├─ Valid moves: {valid_moves}")
        
        if is_max_turn:
            max_score = float('-inf')
            best_move = None
            
            for move in valid_moves:
                new_state = state - move
                print(f"{indent}  ├─ Trying move {move} → state {new_state}")
                
                score, _, _ = self.minimax_with_tree(new_state, False, depth + 1)
                
                if score > max_score:
                    max_score = score
                    best_move = move
                    print(f"{indent}  │  └─ New best! Score: {score}")
                else:
                    print(f"{indent}  │  └─ Score: {score} (not better)")
            
            print(f"{indent}  └─ MAX chooses move {best_move} with score {max_score}")
            return (max_score, best_move, f"MAX picks {best_move}")
            
        else:  # MIN turn
            min_score = float('inf')
            best_move = None
            
            for move in valid_moves:
                new_state = state - move
                print(f"{indent}  ├─ Trying move {move} → state {new_state}")
                
                score, _, _ = self.minimax_with_tree(new_state, True, depth + 1)
                
                if score < min_score:
                    min_score = score
                    best_move = move
                    print(f"{indent}  │  └─ New best! Score: {score}")
                else:
                    print(f"{indent}  │  └─ Score: {score} (not better)")
            
            print(f"{indent}  └─ MIN chooses move {best_move} with score {min_score}")
            return (min_score, best_move, f"MIN picks {best_move}")


def create_strategy_table(max_num: int = 10):
    """Create a strategy table showing optimal moves for each state"""
    print("\n" + "=" * 50)
    print("OPTIMAL STRATEGY TABLE")
    print("=" * 50)
    print("State | Best Move | Result | Explanation")
    print("-" * 50)
    
    for state in range(max_num, 0, -1):
        visualizer = SimpleMinimaxVisualizer()
        # Suppress tree output for table
        import sys
        import io
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        
        score, best_move, _ = visualizer.minimax_with_tree(state, True, 0)
        
        sys.stdout = old_stdout
        
        result = "WIN" if score > 0 else "LOSE"
        
        # Mathematical insight
        if state % 4 == 0:
            explanation = "Multiple of 4 - losing position"
        else:
            target = (state // 4) * 4
            explanation = f"Force opponent to {target} (multiple of 4)"
            
        print(f"  {state:2d}  |     {best_move}     | {result:4s} | {explanation}")


def demonstrate_minimax():
    """Interactive demonstration of minimax algorithm"""
    print("\n" + "=" * 50)
    print("MINIMAX ALGORITHM DEMONSTRATION")
    print("=" * 50)
    
    while True:
        try:
            start = int(input("\nEnter starting number (1-10, or 0 to exit): "))
            
            if start == 0:
                break
                
            if not 1 <= start <= 10:
                print("Please enter a number between 1 and 10")
                continue
                
            print(f"\n--- Analyzing game tree for starting position {start} ---\n")
            
            visualizer = SimpleMinimaxVisualizer()
            score, best_move, explanation = visualizer.minimax_with_tree(start, True, 0)
            
            print("\n" + "=" * 50)
            print("ANALYSIS COMPLETE")
            print("=" * 50)
            print(f"Starting position: {start}")
            print(f"Best first move: {best_move}")
            print(f"Expected outcome: {'WIN for first player' if score > 0 else 'LOSS for first player'}")
            
            # Show the pattern
            if start % 4 == 0:
                print("\n💡 Insight: Starting at a multiple of 4 is a losing position!")
                print("   No matter what you do, your opponent can force you back to multiples of 4.")
            else:
                print(f"\n💡 Insight: You can win by forcing your opponent to multiples of 4!")
                print(f"   Best move {best_move} leads to {start - best_move}, keeping control.")
                
        except ValueError:
            print("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\nExiting...")
            break


def explain_algorithm():
    """Explain how the minimax algorithm works"""
    print("\n" + "=" * 50)
    print("HOW MINIMAX WORKS IN THIS GAME")
    print("=" * 50)
    
    explanation = """
The Minimax Algorithm:
---------------------
1. The algorithm assumes both players play PERFECTLY
2. MAX player (you/AI) wants to maximize the score
3. MIN player (opponent) wants to minimize the score
4. We assign scores: +1 for MAX win, -1 for MIN win

Decision Process:
----------------
• At each state, we explore ALL possible moves
• We recursively evaluate each resulting position
• MAX chooses the move with the HIGHEST score
• MIN chooses the move with the LOWEST score
• We work backwards from terminal states (0)

Why It Works:
------------
• The game tree is finite and small
• We can explore ALL possibilities
• This gives us PERFECT play
• The AI will NEVER lose if a win is possible

Mathematical Pattern:
--------------------
• Positions at multiples of 4 (0, 4, 8, 12, 16, 20) are LOSING
• From any non-multiple of 4, you can force opponent to a multiple of 4
• From a multiple of 4, any move leaves a non-multiple for opponent
• Therefore: Avoid multiples of 4 to win!

Example with 5:
--------------
State 5 → Can move to 4, 3, or 2
• Move to 4: Opponent is at multiple of 4 (losing for them)
• Move to 3: Opponent can force you back to multiple of 4
• Move to 2: Opponent can force you back to multiple of 4
BEST: Subtract 1 to reach 4!
"""
    print(explanation)


def main():
    """Main menu for the visualization tool"""
    while True:
        print("\n" + "=" * 50)
        print("MINIMAX VISUALIZATION TOOL")
        print("=" * 50)
        print("1. See complete game tree (interactive)")
        print("2. View optimal strategy table")
        print("3. Learn how minimax works")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            demonstrate_minimax()
        elif choice == "2":
            create_strategy_table(21)
        elif choice == "3":
            explain_algorithm()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()