# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py

# Run with CORS/XSRF disabled (used in devcontainer)
streamlit run streamlit_app.py --server.enableCORS false --server.enableXsrfProtection false
```

There are no tests, no linter configuration, and no build step.

## Architecture

This is a single-file Streamlit app (`streamlit_app.py`) with no backend, no database, and no module separation. All logic lives in one file.

**Data layer**: All ticket data is stored in `st.session_state["df"]` as a Pandas DataFrame. Data is generated once on first load (100 random tickets with a fixed seed of 42) and persists only for the browser session — there is no persistence between sessions.

**App sections** (top to bottom in the file):

1. **Session state init** — generates the initial DataFrame with fake tickets (ID, Issue, Status, Priority, Date Submitted).
2. **Add Ticket form** — `st.form` that appends a new row to `st.session_state["df"]`.
3. **Existing Tickets editor** — `st.data_editor` allowing inline edits; ID and Date Submitted columns are locked.
4. **Statistics** — Altair charts (bar + pie) and `st.metric` widgets derived from the current DataFrame state; they react automatically to edits.

**Key Streamlit idioms in use**: `st.session_state`, `st.form` / `st.form_submit_button`, `st.data_editor` with `column_config`, `st.columns`, `st.metric`, and Altair charts via `st.altair_chart`.

## Dependencies

Only `streamlit` is declared in `requirements.txt`. The app also imports `pandas`, `altair`, `numpy`, and `datetime`, which are installed transitively by Streamlit.
