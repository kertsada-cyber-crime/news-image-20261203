# The World — Thursday, 3 December 2026

One image that sums up Thursday 3 December 2026's world news, as a
newspaper front page: India expands its Parliament to 850 seats; a Russian
missile hits a Kyiv shopping centre; November is the first month past 2°C
of warming; Warren Buffett dies at 96; Kim Jong Un wraps up his first
state visit to Beijing; 224 die as a migrant boat capsizes off Mauritania;
Nepal declares 3,915 flood missing dead — plus five more stories.

Every story was verified against trusted reporting (Reuters, AP, BBC,
Copernicus, WMO) for 3 December 2026. The illustration is an original
drawing, not a photograph of any real person.

## Run

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It needs no network and writes identical bytes on
every run:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`entry.png` is a 1024×1024 PNG, 161,269 bytes. `gen_image.py` (Pillow)
draws it; the submitted program itself only copies it.

## Licence

MIT — see LICENSE.
