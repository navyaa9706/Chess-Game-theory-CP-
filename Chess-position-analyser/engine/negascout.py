import time
from engine.board_converter import board_to_fen
from engine.evaluation import evaluate_board
import chess

DEPTH = 4
nodes = 0


def analyse_position_negascout(ui_board, turn):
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
        print("\nNEGASCOUT")
        print("Game Over:", board.result())

        return None, 0, nodes, 0

    best_move = None
    best_score = float("-inf")

    start = time.time()

    for move in board.legal_moves:
        board.push(move)

        score = -negascout(
            board,
            DEPTH - 1,
            float("-inf"),
            float("inf")
        )

        board.pop()

        if score > best_score:
            best_score = score
            best_move = move

    total_time = time.time() - start

    print("\nNEGASCOUT")
    print("Best Move:", best_move)
    print("Score:", best_score)
    print("Nodes:", nodes)
    print("Time:", round(total_time, 5), "sec")

    return best_move, best_score, nodes, total_time


def negascout(board, depth, alpha, beta):
    global nodes
    nodes += 1

    # TERMINAL / LEAF CHECK
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    b = beta
    first = True

    for move in board.legal_moves:
        board.push(move)

        if first:
            score = -negascout(
                board,
                depth - 1,
                -b,
                -alpha
            )
        else:
            score = -negascout(
                board,
                depth - 1,
                -alpha - 1,
                -alpha
            )

            if alpha < score < beta:
                score = -negascout(
                    board,
                    depth - 1,
                    -beta,
                    -score
                )

        board.pop()

        alpha = max(alpha, score)

        if alpha >= beta:
            break

        b = alpha + 1
        first = False

    return alpha