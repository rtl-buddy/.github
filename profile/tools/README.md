# Regenerating the profile pictures

The routed-layout and Neovim pictures in `profile/assets/` come from the
[project template](https://github.com/rtl-buddy/rtl-buddy-project-template). Each has a light and a
dark variant with a transparent background; the README switches between them with `<picture>`.

## Routed layout (`routed-light.png`, `routed-dark.png`)

In the template:

```bash
bash synth/demo_tiny_alu_subsys/download_pdk.sh
uv run rb synth demo_tiny_alu_subsys_synth_nangate45 -c synth/demo_tiny_alu_subsys/synth.yaml
uv run rb pnr demo_tiny_alu_subsys_pnr_nangate45 -c pnr/demo_tiny_alu_subsys/pnr.yaml -l 1000
uv run rb pnr-export demo_tiny_alu_subsys_pnr_nangate45 -c pnr/demo_tiny_alu_subsys/pnr.yaml -l 1000 --png
```

Then one anti-aliased mask per GDS layer with KLayout, composited into ink on transparent:

```bash
GDS=pnr/demo_tiny_alu_subsys/artefacts/demo_tiny_alu_subsys_pnr_nangate45/demo_tiny_alu_subsys_synth_top.gds
mkdir masks
klayout -zz -nc -rd in_gds=$PWD/$GDS -rd out_dir=$PWD/masks -rd px=1800 -r gds_masks.py
W="11_0=.2 13_0=.5 15_0=.62 17_0=.78 19_0=.88 21_0=.92 235_0=.07 9_0=.1"
uv run --no-project --with pillow python gds_compose.py masks routed-light.png "#1f2328" $W
uv run --no-project --with pillow python gds_compose.py masks routed-dark.png  "#e6edf3" $W
```

The weights are ink opacity per Nangate45 layer (`layer_datatype`); higher metals are darker.

## Neovim (`nvim-wave-light.png`, `nvim-wave-dark.png`)

`nvim_grid.py` attaches to an embedded Neovim as a UI and dumps the screen grid; `nvim_render.py`
turns the grid into HTML, which headless Chrome screenshots at 2x. `PLUGIN` is a checkout of
[rtl-buddy-nvim](https://github.com/rtl-buddy/rtl-buddy-nvim); `WAVE_VALUE` is what `rb wave` sets
on the Neovim it launches. Run from the template root:

```bash
for bg in light dark; do
  PLUGIN=/path/to/rtl-buddy-nvim BG=$bg WAVE_VALUE="8'h46" \
    uv run --no-project --with pynvim python nvim_grid.py grid-$bg.json 68 15 \
    -u nvim_init.lua +46 -c 'normal! zz' verif/demo_tiny_alu/tb_top.sv
  python3 nvim_render.py grid-$bg.json nvim-$bg.html   # prints width and height
  chrome --headless --hide-scrollbars --default-background-color=00000000 \
    --force-device-scale-factor=2 --window-size=571,300 \
    --screenshot=nvim-wave-$bg.png file://$PWD/nvim-$bg.html
done
```
