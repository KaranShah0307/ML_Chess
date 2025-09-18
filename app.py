# chess_app.py
import streamlit as st
import chess
import chess.svg
import streamlit.components.v1 as components
from io import StringIO

# Initialize session state for the board and selection
if 'board' not in st.session_state:
    st.session_state.board = chess.Board()
if 'selected_square' not in st.session_state:
    st.session_state.selected_square = None

st.title("♟️ Streamlit Chessboard")

def render_svg(svg_string):
    """Render SVG string in Streamlit."""
    b64 = svg_string.encode("utf-8").decode("utf-8")
    components.html(b64, height=500)

def draw_board(board):
    svg = chess.svg.board(board, size=500)
    render_svg(svg)

draw_board(st.session_state.board)

# Input handling
st.write("Select your move:")

# Dropdowns for selecting squares
square_names = [chess.square_name(sq) for sq in chess.SQUARES]

from_square = st.selectbox("From", square_names)
to_square = st.selectbox("To", square_names)

# Make a move
if st.button("Move"):
    move = chess.Move.from_uci(from_square + to_square)
    if move in st.session_state.board.legal_moves:
        st.session_state.board.push(move)
    else:
        st.error("Illegal move!")

# Reset board
if st.button("Reset"):
    st.session_state.board = chess.Board()
    st.session_state.selected_square = None
