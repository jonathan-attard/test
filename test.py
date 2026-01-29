# Simple Tic Tac Toe game
import random

def print_board(board):
	print("\n")
	for row in board:
		print(" | ".join(row))
		print("-" * 5)

def check_win(board, player):
	# Check rows, columns and diagonals
	for i in range(3):
		if all([cell == player for cell in board[i]]):
			return True
		if all([board[j][i] == player for j in range(3)]):
			return True
	if all([board[i][i] == player for i in range(3)]):
		return True
	if all([board[i][2 - i] == player for i in range(3)]):
		return True
	return False

def check_draw(board):
	return all(cell in ['X', 'O'] for row in board for cell in row)


def get_available_moves(board):
	moves = []
	for i in range(3):
		for j in range(3):
			if board[i][j] not in ['X', 'O']:
				moves.append((i, j))
	return moves

def main():
	board = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]
	while True:
		print_board(board)
		# Player move (X)
		move = input("Your move (1-9): ")
		if not move.isdigit() or int(move) < 1 or int(move) > 9:
			print("Invalid input. Try again.")
			continue
		move = int(move) - 1
		row, col = divmod(move, 3)
		if board[row][col] in ['X', 'O']:
			print("Cell already taken. Try again.")
			continue
		board[row][col] = 'X'
		if check_win(board, 'X'):
			print_board(board)
			print("You win!")
			break
		if check_draw(board):
			print_board(board)
			print("It's a draw!")
			break
		# Bot move (O)
		available = get_available_moves(board)
		if available:
			bot_move = random.choice(available)
			board[bot_move[0]][bot_move[1]] = 'O'
			print(f"Bot chose cell {(bot_move[0]*3 + bot_move[1] + 1)}.")
			if check_win(board, 'O'):
				print_board(board)
				print("Bot wins!")
				break
			if check_draw(board):
				print_board(board)
				print("It's a draw!")
				break

if __name__ == "__main__":
	main()