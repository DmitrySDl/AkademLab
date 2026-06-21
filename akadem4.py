import math
from copy import deepcopy

import time
BOARD_SIZE = 4
WIN_LENGTH = 3

HUMAN = "X"
AI = "O"
EMPTY = "."


# Создание пустого поля
def create_board():
    return [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]


# Вывод в консоль игрового поля
def print_board(board):
    print("\n  " + " ".join(str(i) for i in range(BOARD_SIZE)))
    for i, row in enumerate(board):
        print(i, " ".join(row))
    print()


# Проверка победы
def is_win(board, player):

    # Проверка горизонталей
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE - WIN_LENGTH + 1):
            if all(board[r][c + i] == player for i in range(WIN_LENGTH)):
                return True

    # Проверка вертикалей
    for c in range(BOARD_SIZE):
        for r in range(BOARD_SIZE - WIN_LENGTH + 1):
            if all(board[r + i][c] == player for i in range(WIN_LENGTH)):
                return True

    # Проверка диагоналей
    for r in range(BOARD_SIZE - WIN_LENGTH + 1):
        for c in range(BOARD_SIZE - WIN_LENGTH + 1):
            if all(board[r + i][c + i] == player for i in range(WIN_LENGTH)):
                return True

    # Проверка обратных диагоналей
    for r in range(BOARD_SIZE - WIN_LENGTH + 1):
        for c in range(WIN_LENGTH - 1, BOARD_SIZE):
            if all(board[r + i][c - i] == player for i in range(WIN_LENGTH)):
                return True

    return False


# Проверка ничьей
def is_draw(board):
    return all(
        board[r][c] != EMPTY
        for r in range(BOARD_SIZE)
        for c in range(BOARD_SIZE)
    )


# Генерация всех возможных ходов
def get_valid_moves(board):
    moves = []

    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == EMPTY:
                moves.append((r, c))

    return moves



    """
    Здесь студент реализует свою оценочную функцию.

    Должна возвращать число:
    > 0 если позиция выгодна X
    < 0 если позиция выгодна O
    """

    # TODO: реализовать собственную эвристику


def heuristic(board):
    score = 0
    lines = []

    # строки
    for r in range(BOARD_SIZE):
        lines.append([board[r][c] for c in range(BOARD_SIZE)])

    # столбцы
    for c in range(BOARD_SIZE):
        lines.append([board[r][c] for r in range(BOARD_SIZE)])

    # диагонали
    for r in range(BOARD_SIZE - WIN_LENGTH + 1):
        for c in range(BOARD_SIZE - WIN_LENGTH + 1):
            lines.append([board[r + i][c + i] for i in range(WIN_LENGTH)])

    # обратные диагонали
    for r in range(BOARD_SIZE - WIN_LENGTH + 1):
        for c in range(WIN_LENGTH - 1, BOARD_SIZE):
            lines.append([board[r + i][c - i] for i in range(WIN_LENGTH)])

    for line in lines:
        x_count = line.count(HUMAN)
        o_count = line.count(AI)

        if o_count == 0:
            score += x_count * x_count * 10

        if x_count == 0:
            score -= o_count * o_count * 10

    return score


# ============================================
# МИНИМАКС С ОГРАНИЧЕНИЕМ ГЛУБИНЫ (ToDo)
# ============================================

    """
    board — текущее поле
    depth — текущая глубина
    is_max_turn — True, если ход Maximizer (X)
    max_depth — ограничение глубины

    Возвращает:
    (оценка, (row, col))
    """

def minimax(board, depth, is_max_turn, max_depth):
    # Проверка терминальных состояний
    if is_win(board, HUMAN):
        return 100, None

    if is_win(board, AI):
        return -100, None

    if is_draw(board):
        return 0, None

    # Ограничение глубины
    if depth == max_depth:
        return heuristic(board), None

    valid_moves = get_valid_moves(board)

    # Ход максимизатора (X)
    if is_max_turn:
        best_value = -math.inf
        best_move = None

        for r, c in valid_moves:
            board[r][c] = HUMAN

            value, _ = minimax(board, depth + 1, False, max_depth)

            board[r][c] = EMPTY

            if value > best_value:
                best_value = value
                best_move = (r, c)

        return best_value, best_move

    # Ход минимизатора (O)
    else:
        best_value = math.inf
        best_move = None

        for r, c in valid_moves:
            board[r][c] = AI

            value, _ = minimax(board, depth + 1, True, max_depth)

            board[r][c] = EMPTY

            if value < best_value:
                best_value = value
                best_move = (r, c)

        return best_value, best_move




    return worst_value, best_move


# ХОД ИИ (ToDo)
def ai_move(board, max_depth=2):
    """
    Делает ход ИИ, возвращает обновлённое поле.
    """

    print("ИИ думает...")

    start_time = time.time()

    value, move = minimax(
        board,
        depth=0,
        is_max_turn=False,
        max_depth=max_depth

    )

    end_time = time.time()

    print(f"Оценка позиции: {value}")
    print(f"ИИ выбирает ход: {move}")
    print(f"Глубина поиска: {max_depth}")
    print(f"Время расчета: {end_time - start_time:.4f} сек.")

    if move is not None:
        r, c = move
        board[r][c] = AI

    return board


# ХОД ЧЕЛОВЕКА
def human_move(board):

    while True:
        try:
            r = int(input("Введите номер строки: "))
            c = int(input("Введите номер столбца: "))

            if (
                0 <= r < BOARD_SIZE and
                0 <= c < BOARD_SIZE and
                board[r][c] == EMPTY
            ):
                board[r][c] = HUMAN
                return board

            else:
                print("Некорректный ход.")

        except:
            print("Ошибка ввода.")


# ИГРОВОЙ ЦИКЛ
def play_game():

    board = create_board()

    print("Игра начинается! Вы играете за X.")
    print_board(board)

    while True:

        # Ход человека
        board = human_move(board)
        print_board(board)

        if is_win(board, HUMAN):
            print("Вы победили!")
            break

        if is_draw(board):
            print("Ничья!")
            break

        # Ход ИИ
        board = ai_move(board, max_depth=2)
        print_board(board)

        if is_win(board, AI):
            print("ИИ победил!")
            break

        if is_draw(board):
            print("Ничья!")
            break


if __name__ == "__main__":
    play_game()