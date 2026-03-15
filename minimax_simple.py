"""
Clean Minimax Implementation for Subtract-a-Number
Minimal, easy-to-understand code focusing on the algorithm
"""

def minimax(state, is_maximizing):
    """
    Pure minimax algorithm for the subtract game.
    
    Args:
        state: Current number (game state)
        is_maximizing: True if current player is maximizing
    
    Returns:
        (score, best_move) tuple
        score: 1 if maximizing player wins, -1 if they lose
    """
    
    # Base case: game over (someone reached 0)
    if state == 0:
        # The player who just moved (previous player) wins
        return (-1 if is_maximizing else 1, None)
    
    # Get valid moves (can only subtract 1, 2, or 3, and can't go negative)
    valid_moves = [move for move in [1, 2, 3] if move <= state]
    
    # No valid moves means current player loses
    if not valid_moves:
        return (-1 if is_maximizing else 1, None)
    
    # Recursive case: try all moves and pick the best
    if is_maximizing:
        best_score = float('-inf')
        best_move = None
        
        for move in valid_moves:
            # Try this move
            new_state = state - move
            # See what happens next (opponent's turn)
            score, _ = minimax(new_state, False)
            
            # Update best if this is better
            if score > best_score:
                best_score = score
                best_move = move
                
        return (best_score, best_move)
    
    else:  # Minimizing player
        best_score = float('inf')
        best_move = None
        
        for move in valid_moves:
            # Try this move
            new_state = state - move
            # See what happens next (opponent's turn)
            score, _ = minimax(new_state, True)
            
            # Update best if this is better (lower for minimizing)
            if score < best_score:
                best_score = score
                best_move = move
                
        return (best_score, best_move)


def minimax_with_memoization(state, is_maximizing, memo=None):
    """
    Optimized minimax with memoization (dynamic programming).
    Much faster for larger game trees.
    """
    if memo is None:
        memo = {}
    
    # Check if we've already computed this state
    key = (state, is_maximizing)
    if key in memo:
        return memo[key]
    
    # Base case
    if state == 0:
        result = (-1 if is_maximizing else 1, None)
        memo[key] = result
        return result
    
    # Get valid moves
    valid_moves = [move for move in [1, 2, 3] if move <= state]
    
    if not valid_moves:
        result = (-1 if is_maximizing else 1, None)
        memo[key] = result
        return result
    
    # Recursive case with memoization
    if is_maximizing:
        best_score = float('-inf')
        best_move = None
        
        for move in valid_moves:
            score, _ = minimax_with_memoization(state - move, False, memo)
            if score > best_score:
                best_score = score
                best_move = move
    else:
        best_score = float('inf')
        best_move = None
        
        for move in valid_moves:
            score, _ = minimax_with_memoization(state - move, True, memo)
            if score < best_score:
                best_score = score
                best_move = move
    
    result = (best_score, best_move)
    memo[key] = result
    return result


def play_perfect_game():
    """
    Simulate a game where the AI plays perfectly using minimax.
    """
    current = 21
    print(f"Starting with {current}")
    print("You can subtract 1, 2, or 3. First to 0 wins!\n")
    
    human_turn = True
    
    while current > 0:
        if human_turn:
            # Human's turn
            print(f"Current number: {current}")
            valid = [m for m in [1, 2, 3] if m <= current]
            print(f"Valid moves: {valid}")
            
            while True:
                try:
                    move = int(input("Your move: "))
                    if move in valid:
                        current -= move
                        break
                    else:
                        print("Invalid move! Try again.")
                except ValueError:
                    print("Please enter a number.")
        else:
            # AI's turn using minimax
            print(f"\nAI is thinking... (current: {current})")
            score, best_move = minimax_with_memoization(current, True)
            
            if score > 0:
                print(f"AI: I'm in a winning position!")
            else:
                print(f"AI: I'm in a losing position, but I'll play my best move.")
            
            print(f"AI subtracts {best_move}")
            current -= best_move
        
        # Check for winner
        if current == 0:
            if human_turn:
                print("\n🎉 You win! Well played!")
            else:
                print("\n🤖 AI wins! The minimax algorithm is unbeatable from winning positions!")
            break
        
        human_turn = not human_turn
        print()


def analyze_positions():
    """
    Analyze all positions to understand the game's strategy.
    """
    print("Position Analysis (using Minimax):")
    print("-" * 40)
    print("Pos | Best | Result | Pattern")
    print("-" * 40)
    
    winning_positions = []
    losing_positions = []
    
    for pos in range(1, 22):
        score, best_move = minimax_with_memoization(pos, True)
        result = "WIN" if score > 0 else "LOSE"
        
        if score > 0:
            winning_positions.append(pos)
        else:
            losing_positions.append(pos)
        
        # Identify pattern
        if pos % 4 == 0:
            pattern = "Multiple of 4 (losing)"
        else:
            pattern = f"Not mult of 4 (winning)"
        
        print(f" {pos:2d} |  {best_move}  | {result:4s} | {pattern}")
    
    print("\n" + "=" * 40)
    print("KEY INSIGHT:")
    print("=" * 40)
    print("Losing positions:", [x for x in losing_positions if x <= 20])
    print("These are all multiples of 4!")
    print("\nWinning strategy: Always leave your opponent on a multiple of 4.")
    print("If you start on 21, subtract 1 to leave opponent on 20.")
    print("Then whatever they do, you can get back to a multiple of 4.")


def demonstrate_algorithm():
    """
    Step-by-step demonstration of minimax for small examples.
    """
    print("\n" + "=" * 50)
    print("MINIMAX STEP-BY-STEP")
    print("=" * 50)
    
    for start_pos in [3, 4, 5]:
        print(f"\nAnalyzing position {start_pos}:")
        print("-" * 30)
        
        # Show all possible moves and their outcomes
        valid_moves = [m for m in [1, 2, 3] if m <= start_pos]
        
        for move in valid_moves:
            new_pos = start_pos - move
            # What happens if we make this move?
            opponent_score, opponent_move = minimax(new_pos, False)
            
            # Since opponent is minimizing, negative score is good for them
            if opponent_score < 0:
                print(f"  Move {move} → Position {new_pos}: Opponent wins")
            else:
                print(f"  Move {move} → Position {new_pos}: We win!")
        
        # What's the best move?
        best_score, best_move = minimax(start_pos, True)
        if best_score > 0:
            print(f"Best move: {best_move} (winning position)")
        else:
            print(f"Best move: {best_move} (losing position, but least bad)")


if __name__ == "__main__":
    print("=" * 50)
    print("MINIMAX ALGORITHM FOR SUBTRACT-A-NUMBER")
    print("=" * 50)
    print("\nOptions:")
    print("1. Play against perfect AI")
    print("2. Analyze all positions")
    print("3. See step-by-step demonstration")
    
    choice = input("\nSelect (1-3): ")
    
    if choice == "1":
        play_perfect_game()
    elif choice == "2":
        analyze_positions()
    elif choice == "3":
        demonstrate_algorithm()
    else:
        # Default: show a quick demo
        print("\nQuick demo - Best moves for positions 1-10:")
        for i in range(1, 11):
            score, move = minimax_with_memoization(i, True)
            result = "WIN" if score > 0 else "LOSE"
            print(f"Position {i}: Best move = {move}, Result = {result}")