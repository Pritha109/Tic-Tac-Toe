import streamlit as st
import numpy as np

# Initialize session state
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3,3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False

# Winner logic
def check_winner(b):
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"
    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"
    if not 0 in b:
        return "DRAW"
    return None

# UI Title
st.markdown("<h1 style='text-align: center;'>🎮 Tic Tac Toe</h1>", unsafe_allow_html=True)

# Show current player
player = "X" if st.session_state.current == 1 else "O"
st.markdown(f"<h3 style='text-align: center;'>Player: {player}</h3>", unsafe_allow_html=True)

# Board UI
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        val = st.session_state.board[i, j]
        text = " "
        if val == 1:
            text = "❌"
        elif val == -1:
            text = "⭕"

        if cols[j].button(text, key=f"{i}{j}", use_container_width=True):
            if st.session_state.board[i, j] == 0 and not st.session_state.game_over:
                st.session_state.board[i, j] = st.session_state.current

                result = check_winner(st.session_state.board)

                if result:
                    st.session_state.game_over = True
                    if result == "DRAW":
                        st.success("😮 It's a Draw!")
                    else:
                        st.success(f"🎉 {result} Wins!")

                st.session_state.current *= -1

# Reset button
if st.button("🔄 Restart Game"):
    st.session_state.board = np.zeros((3,3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False