import joblib
import numpy as np
import chess
import chess.pgn

# Load model
rf_model = joblib.load("models/model_rf.pkl")

# Simple FEN feature extractor
def extract_features_from_fen(fen):
    board = chess.Board(fen)
    
    features = []
    features.append(board.fullmove_number)  # Move count
    features.append(int(board.turn))  # Whose turn: 0=Black, 1=White
    features.append(board.legal_moves.count())  # Legal move count

    # Piece count by type
    pieces = [chess.PAWN, chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN]
    for piece in pieces:
        features.append(len(board.pieces(piece, chess.WHITE)))
        features.append(len(board.pieces(piece, chess.BLACK)))

    return np.array(features).reshape(1, -1)

def predict_rating_rf(fen,white_rating=1500, black_rating=1500, opening_name="Sicilian Defense"):
    rf_model = joblib.load("model_rf_rating.pkl")
    features = fen_to_features(fen)
    prediction = rf_model.predict([features])
    return prediction[0]

def fen_to_features(fen):
    board = chess.Board(fen)
    features = [
        int(board.turn),  # 1 for white to move, 0 for black
        board.fullmove_number,
        len(list(board.legal_moves))
    ]
    return features
