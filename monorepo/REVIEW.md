# Review — monorepo-v1

Checked with `hyperframes check` (0 errors; 1 warning `timeline_track_too_dense`, accepted: captions live in index.html) and `snapshot --review` (beats, seams, phone width).

## Fixed during review
- Repo cards in scene 02 overlapped each other's text → moved to a wider staircase.
- "Sửa 4 dự án · 1 pull request" and the Nx source line were on screen under their read time → result lands on "nên có thể sửa", source line shows with the panel.
- Closing lines held < 2 s → project tail raised to 4.4 s.
- Dependency graph (06) competed with the orange network in its background image → 0.8 dim and 6 px light edges.

## Known limits
- Voice is VieNeu's default preset "Hải Đăng" (the "Thiện Minh" preset did not match because catalog labels carry extra text; fixed for next runs).
- Captions are timed proportionally to characters inside each scene's voice clip, not word-aligned.
- Music: MusicGen-small (CC-BY-NC weights) → non-commercial use only. Sound was measured, not listened to.
- Illustrative values: PR numbers, commit hash, 24 CI tasks, graph project names.
