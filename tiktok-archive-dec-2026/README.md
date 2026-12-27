# TikTok archive, December 2026

Everything made for the T-1220 and T-1227 weeks, so nothing depends on a desktop folder.

- `posts-T-1227/`: the 14 posts for 28 Dec 2026 to 3 Jan 2027, one folder each. Original files, not compressed. The videos are silent on purpose; a TikTok sound is added when posting.
  - `full caption.txt` is the long version (TikTok's app takes up to 4,000 characters).
  - `buffer caption.txt` is the trimmed version (Buffer stops at 2,200 characters).
  - Folder times are Toronto time.
- `posts-T-1220/`: the week before. Videos are lighter 1080p copies, carousel pages are JPEGs. Carousels 04 and 08 were never posted; both were reworked for T-1227 (02 and 04).
- `clips/`: widget clips without text. `n01` to `n13` are T-1227, the rest T-1220.
- `stills/`
  - `widgets-light/`, `widgets-dec22/`: widget stills at 3x.
  - `screens/`: crops of the Libellus v1.3 demo workspace, light and dark. The names, dates and readings are example data.
  - `backgrounds/`: composed or darkened frames used in videos 05 and 11.
- `code/`: how it was made. Paths inside point at the cloud workspace, so adjust them first.
  - `capture.py`, `details.py`, `shots.yaml`: stills of the Notion pages.
  - `film.py`, `film27.py`, `stills27.py`: film the live widgets frame by frame at any date.
  - `mk27.py`, `cine_1227.py`, `specs/`: text and timing on top of `../libellus-assets-upload/assets/libellus_cine.py`. `cine_1220.py` holds the base styles.
  - `carousel_build.py` (imported as `build`), `carousel_1227.py`: carousel pages from HTML.
  - `captions_1227.py`: the long captions.

Art and fonts are in `../libellus-assets-upload/assets/`. Older footage is in `../libellus-footage-dec-2026/` and `../libellus-footage-v1.1/`.
