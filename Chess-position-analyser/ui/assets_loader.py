import pygame
import os

#================= IMAGES =================
def load_images():
    piece_files = {
        "wP": "wp.png", "wR": "wr.png", "wN": "wn.png",
        "wB": "wb.png", "wQ": "wq.png", "wK": "wk.png",
        "bP": "bp.png", "bR": "br.png", "bN": "bn.png",
        "bB": "bb.png", "bQ": "bq.png", "bK": "bk.png"
    }

    images = {}

    for piece, filename in piece_files.items():
        path = os.path.join("assets/images", filename)
        if os.path.exists(path):
            images[piece] = pygame.image.load(path).convert_alpha()

    return images


# ================= PRESETS =================

def get_presets():
    return {
        "Starting Position": [
        ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],  # 8
        ["bP"]*8,                                          # 7
        [None]*8,                                          # 6
        [None]*8,                                          # 5
        [None]*8,                                          # 4
        [None]*8,                                          # 3
        ["wP"]*8,                                          # 2
        ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],  # 1
        ],
        "Clear board":[
            [None]*8,
            [None]*8,
            [None]*8,
            [None]*8,
            [None]*8,
            [None]*8,
            [None]*8,
            [None]*8,
        ],
        "Mate in 2": [
        ["bR", None, None, None, None, "bR", "bK", None],  # 8
        ["bQ", None, None, None, None, "bP", "bP", "bP"],  # 7
        [None]*8,                                          # 6
        [None]*8,                                          # 5
        [None]*8,                                          # 4
        [None]*8,                                          # 3
        [None, "wB", None, None, None, "wP", None, None],  # 2
        [None, "wK", None, None, None, None, "wR", None],  # 1
        ],
        "Custom Position": [
        ["bQ", None, "bR", None, None, None, None, "bK"],  # 8
        [None, None, None, None, None, None, "bP", "bP"],  # 7
        [None]*8,                                          # 6
        [None, None, None, "wQ", None, None, "wN", None],  # 5
        [None]*8,                                          # 4
        [None]*8,                                          # 3
        [None]*8,                                          # 2
        [None, "wK", None, None, None, None, None, None],  # 1
       ]
    }


def load_preset(board, piece_count, preset_board):

    # reset board
    for r in range(8):
        for c in range(8):
            board[r][c] = preset_board[r][c]

    # reset counts
    for k in piece_count:
        piece_count[k] = 0

    # recount
    for row in board:
        for p in row:
            if p:
                piece_count[p] += 1