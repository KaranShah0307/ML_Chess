import zstandard as zstd
import pandas as pd
import io

compressed_path = "lichess_db_puzzle.csv.zst"
output_path = "data/mini_puzzles.csv"
max_rows = 10000

# Decompress and stream only a few lines at a time
print("Streaming decompressed CSV...")

with open(compressed_path, "rb") as compressed_file:
    dctx = zstd.ZstdDecompressor()
    with dctx.stream_reader(compressed_file) as reader:
        text_stream = io.TextIOWrapper(reader, encoding='utf-8')
        df = pd.read_csv(text_stream, nrows=max_rows, usecols=[
            "PuzzleId", "FEN", "Moves", "Rating", "Themes"
        ])

# Save result
print("Saving extracted puzzle CSV...")
df.to_csv(output_path, index=False)
print(f"✅ Puzzle export complete! Saved to: {output_path}")
