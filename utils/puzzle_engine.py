import pandas as pd
import random
import chess

# Load puzzle dataset
PUZZLE_FILE = "data/mini_puzzles.csv"

def load_puzzles(n=100):
    df = pd.read_csv(PUZZLE_FILE)
    df.dropna(subset=["FEN", "Moves"], inplace=True)
    df = df.sample(n=n, random_state=42).reset_index(drop=True)
    return df

def get_random_puzzle(df):
    row = df.sample(1).iloc[0]
    return row["FEN"], row["Moves"].split()[0], row["Rating"], row["Themes"]


def is_move_correct(fen, user_move_uci, correct_move_uci):
    board = chess.Board(fen)
    try:
        move = chess.Move.from_uci(user_move_uci)
        return move == chess.Move.from_uci(correct_move_uci) and move in board.legal_moves
    except:
        return False
