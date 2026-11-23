# Notes for Claude

- Read README.md (how the model works) and docs/DESIGN.md (facts, decisions,
  assumptions, open questions) before changing anything.
- The user gives design input a little at a time. Whenever an answer comes in:
  update params.py / build.py, mark the matching question in docs/DESIGN.md as
  ✅ (with the answer), add a decision-log row with the reason, and add a
  session note.
- Do not invent design choices. If something is needed to model a part, use an
  explicit ⚠️ assumption in docs/DESIGN.md and say so to the user.
- Ask before going beyond what was requested.
- After model changes run `uv run shed export` and commit CUTLIST.md with the code.
- The repo is public. The user allows committing at will.
