# Review — it-day-v1

Assets generated on Google Colab (T4): VieNeu-TTS voice, RealVisXL V4.0 images (2 seeds/scene), MusicGen-small bed.
Picks: s05=b, s06=b, rest = a.

Checked with `hyperframes check` (0 errors; 1 warning `timeline_track_too_dense`, accepted: captions live in index.html) and `snapshot --review` plus the closing frames.

## Known limits
- Voice is VieNeu's default preset. Preset names in scenes.json did not match the catalog labels on this run, so no voice samples were produced; the generator now matches by name (fixed in tools/kaggle/it_day_assets.py).
- Captions are timed proportionally to characters inside each scene's voice clip, not word-aligned.
- Music: MusicGen-small (CC-BY-NC weights) → non-commercial use only. Sound was measured, not listened to.
- Illustrative values: ticket LOGIN-142, PR #318, "48 test đạt", course "Bài 3/12".
