# news-image-20261127 (second build)

One picture that sums up Friday 27 November 2026's world news:
36 stories across 7 regions, a big-figure strip, region counts, a
UTC clock line, illustrated featured and mid-size cards with a
source on every story, a world map whose numbered pins match the
story numbers, and a date-check box that lists what was checked
and left out, and why.

The picture is drawn by `picture.py` (Pillow, build time only) from
the story data in `day_data.py`. The submitted program itself is
standard-library only: `main.py` copies the finished `entry.png`
to the output directory, byte for byte, on every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
