# Pins: how images reach Pinterest

Canva export links expire within hours, so a Buffer pin that points at one fails with
"this site doesn't allow pins to be saved" or "update the media URL".

The fix (Dec 10, 2026): Buffer keeps its own copy of every pin image.

1. Export each Canva design as PNG, 1000 x 1500.
2. Archive it here: add `pins/inbox/<batch>.tsv` with one `<design-id><TAB><export-url>` per line and push.
   The `Fetch pin images` workflow saves `pins/<design-id>.png` and removes the inbox file.
   Permanent link: `https://raw.githubusercontent.com/janasilvsch-cyber/libellus-widgets/main/pins/<design-id>.png`
3. Upload that permanent link to Buffer (`upload_asset` with `url`) and attach the returned asset id
   to the post (`create_post` or `edit_post` assets). Buffer hosts it from then on, so nothing expires.

No hourly refresher is needed. The old "Libellus pin image refresher (hourly)" task is retired.
