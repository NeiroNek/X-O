board = [
    ['-', '-', '-'],
    ['-', '-', '-'],
    ['-', '-', '-']
]
turn_list = ["00", "01", "02", "10", "11", "12", "20", "21", "22"]
print("""Классическая игра в крестики нолики
оппоненты делают ход по очереди
первыми всегда ходят крестики
примеры ходов: "01", "02", "11" и т.д.
первое число отвечает за строку, второй за столбец.""")
def board_print(board):
    row = [' ', '0', '1', '2']
    board_display = [row]
    for i in range(3):
        board_display.append([str(i)] + board[i][:])
    board_prints = []
    for line in board_display:
        board_prints.append(' '.join(line))
    return '\n'.join(board_prints)
print(board_print(board))

def game_over(board):
    for row in board:
        if row[0] == row[1] == row[2] != '-':
            print(f"Игра закончена победой {row[0]}")
            return True
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != '-':
            print(f"Игра закончена победой {board[0][col]}")
            return True
    if board[0][0] == board[1][1] == board[2][2] != '-':
        print(f"Игра закончена победой {board[1][1]}")
        return True
    if board[0][2] == board[1][1] == board[2][0] != '-':
        print(f"Игра закончена победой {board[1][1]}")
        return True
    for row in board:
        if '-' in row:
            return False
    print("Ничья")
    return True

turns = []
count = 0
while True:
    if game_over(board):
        break
    turn = input("Сделайте ход: ")
    if turn not in turn_list:
        print("Введите двузначное число не выходящее за рамки поля.")
        continue
    if board[int(turn[0])][int(turn[1])] != "-":
        print("Клетка уже занята. Повторите ввод.")
        continue
    if count % 2 == 0:
        board[int(turn[0])][int(turn[1])] = 'x'
        print(board_print(board))
        count += 1
        turns.append(turn)
    else:
        board[int(turn[0])][int(turn[1])] = 'o'
        print(board_print(board))
        count += 1
        turns.append(turn)
