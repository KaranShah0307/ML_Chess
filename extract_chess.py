import zstandard as zstd
import chess.pgn
import pandas as pd
import os

# Step 1: Decompress the PGN file
compressed_path = "lichess_db_standard_rated_2013-01.pgn.zst"
decompressed_path = "lichess_data.pgn"

if not os.path.exists(decompressed_path):
    print("Decompressing PGN...")
    with open(compressed_path, "rb") as compressed:
        dctx = zstd.ZstdDecompressor()
        with open(decompressed_path, "wb") as out:
            dctx.copy_stream(compressed, out)
    print("Decompression done.")

# Step 2: Parse PGN and limit to ~10k games
games = []
max_games = 10000  # adjust for size
print("Parsing games...")

with open(decompressed_path, "r", encoding="utf-8") as pgn_file:
    while len(games) < max_games:
        game = chess.pgn.read_game(pgn_file)
        if game is None:
            break

        try:
            board = game.board()
            moves_san = board.variation_san(game.mainline_moves())

            game_data = {
                "white_id": game.headers.get("White", ""),
                "black_id": game.headers.get("Black", ""),
                "white_rating": int(game.headers.get("WhiteElo", 0)),
                "black_rating": int(game.headers.get("BlackElo", 0)),
                "winner": "white" if game.headers.get("Result") == "1-0"
                          else "black" if game.headers.get("Result") == "0-1"
                          else "draw",
                "moves": moves_san,
                "opening_name": game.headers.get("Opening", "")
            }
            games.append(game_data)
        except:
            continue

# Step 3: Save to lightweight CSV
print("Saving dataset...")
df = pd.DataFrame(games)
os.makedirs("data", exist_ok=True)
df.to_csv("data/mini_chess_dataset.csv", index=False)

print("✅ Export complete! File saved at: data/mini_chess_dataset.csv")
