def init_board():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    return board

def print_board(board):
    for row in board:
        print('|'.join(row))
        print('-'*5)

def move(board, player):
    while True:
        try:
            moves = int(input(f"Игрок {player}, введите номер клетки от 1 до 9: ")) - 1
            if moves < 0 or moves > 8:
                print("Номер клетки должен быть от 1 до 9!")
                continue
            row, col = divmod(moves, 3)
            if board[row][col] == ' ':
                board[row][col] = player
                break
            else:
                print("Эта клетка уже занята, выбери другую.")
        except ValueError:
            print("Введено некорректное значение. Введите число от 1 до 9.")

def winner(board):
    for row in board:
        if row[0] == row[1] == row[2] != ' ':
            return row[0]

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != ' ':
            return board[0][col]

    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]

    return None

def next_move(current_player):
    return 'X' if current_player == 'O' else 'O'

def play_game():
    board = init_board()
    current_player = 'X'

    while True:
        print_board(board)
        move(board, current_player)
        winner_player = winner(board)
        if winner_player:
            print(f"Победитель: {winner_player}")
            break
        elif all(cell != ' ' for row in board for cell in row):
            print("Ничья!")
            break

        current_player = next_move(current_player)

play_game()
