#!/usr/bin/env python3
"""
Simple Tic Tac Toe Game
A console-based tic-tac-toe game for two players.
"""

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as list
        self.current_player = 'X'
    
    def display_board(self):
        """Display the current state of the board"""
        print("\n Current Board:")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("-----------")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("-----------")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
        print()
    
    def display_positions(self):
        """Display the position numbers for reference"""
        print("\n Position Numbers:")
        print(" 1 | 2 | 3 ")
        print("-----------")
        print(" 4 | 5 | 6 ")
        print("-----------")
        print(" 7 | 8 | 9 ")
        print()
    
    def is_valid_move(self, position):
        """Check if the move is valid"""
        return 1 <= position <= 9 and self.board[position - 1] == ' '
    
    def make_move(self, position):
        """Make a move on the board"""
        if self.is_valid_move(position):
            self.board[position - 1] = self.current_player
            return True
        return False
    
    def check_winner(self):
        """Check if there's a winner"""
        # Define winning combinations (indices)
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        
        for combo in winning_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' '):
                return self.board[combo[0]]
        return None
    
    def is_board_full(self):
        """Check if the board is full"""
        return ' ' not in self.board
    
    def switch_player(self):
        """Switch the current player"""
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def reset_game(self):
        """Reset the game to initial state"""
        self.board = [' ' for _ in range(9)]
        self.current_player = 'X'
    
    def play(self):
        """Main game loop"""
        print("=" * 30)
        print("  Welcome to Tic Tac Toe!")
        print("=" * 30)
        self.display_positions()
        
        while True:
            self.display_board()
            
            # Get player input
            try:
                position = int(input(f"Player {self.current_player}, enter your move (1-9): "))
            except ValueError:
                print("Please enter a valid number between 1 and 9!")
                continue
            
            # Make the move
            if not self.make_move(position):
                print("Invalid move! Position is already taken or out of range.")
                continue
            
            # Check for winner
            winner = self.check_winner()
            if winner:
                self.display_board()
                print(f"🎉 Player {winner} wins! 🎉")
                break
            
            # Check for tie
            if self.is_board_full():
                self.display_board()
                print("It's a tie! Good game!")
                break
            
            # Switch player
            self.switch_player()
        
        # Ask if players want to play again
        while True:
            play_again = input("\nDo you want to play again? (y/n): ").lower().strip()
            if play_again in ['y', 'yes']:
                self.reset_game()
                self.play()
                break
            elif play_again in ['n', 'no']:
                print("Thanks for playing! Goodbye!")
                break
            else:
                print("Please enter 'y' for yes or 'n' for no.")


def main():
    """Main function to start the game"""
    game = TicTacToe()
    game.play()


if __name__ == "__main__":
    main()