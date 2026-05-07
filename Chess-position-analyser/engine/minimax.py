import time
from engine.board_converter import board_to_fen
from engine.evaluation import evaluate_board
import chess

DEPTH = 4
nodes = 0


def analyse_position_minimax(ui_board, turn):
    global nodes
    nodes = 0

    fen = board_to_fen(ui_board, turn)
    board = chess.Board(fen)

    # TERMINAL POSITION CHECK
    # Handles:
    # - checkmate
    # - stalemate
    # - insufficient material
    # - repetition
    # - 75-move rule
    if board.is_game_over():
        print("\nMINIMAX")
        print("Game Over:", board.result())

        return None, 0, nodes, 0

    best_move = None
    best_score = float("-inf") if turn == "w" else float("inf")

    start = time.time()

    for move in board.legal_moves:
        board.push(move)

        score = minimax(
            board,
            DEPTH - 1,
            False if turn == "w" else True
        )

        board.pop()

        if turn == "w":
            if score > best_score:
                best_score = score
                best_move = move
        else:
            if score < best_score:
                best_score = score
                best_move = move

    total_time = time.time() - start

    print("\nMINIMAX")
    print("Best Move:", best_move)
    print("Score:", best_score)
    print("Nodes:", nodes)
    print("Time:", round(total_time, 5), "sec")

    return best_move, best_score, nodes, total_time


def minimax(board, depth, maximizing):
    global nodes
    nodes += 1

    # TERMINAL / LEAF CHECK
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    moves = list(board.legal_moves)

    if maximizing:
        max_eval = float("-inf")

        for move in moves:
            board.push(move)

            eval = minimax(
                board,
                depth - 1,
                False
            )

            board.pop()

            max_eval = max(max_eval, eval)

        return max_eval

    else:
        min_eval = float("inf")

        for move in moves:
            board.push(move)

            eval = minimax(
                board,
                depth - 1,
                True
            )

            board.pop()

            min_eval = min(min_eval, eval)

        return min_eval