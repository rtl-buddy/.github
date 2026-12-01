# Attach to an embedded nvim as a real UI (ext_linegrid) and dump the grid.
import json, os, sys, threading, pynvim
out, cols, rows, argv = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
nvim = pynvim.attach("child", argv=["nvim", "--embed"] + argv)
hl, grid, dflt = {0: {}}, [[[" ", 0] for _ in range(cols)] for _ in range(rows)], {}
def on_notify(name, args):
    if name != "redraw": return
    for ev in args:
        kind, calls = ev[0], ev[1:]
        for a in calls:
            if kind == "default_colors_set": dflt.update(fg=a[0], bg=a[1])
            elif kind == "hl_attr_define": hl[a[0]] = a[1]
            elif kind == "grid_clear":
                for r in grid:
                    for c in r: c[0], c[1] = " ", 0
            elif kind == "grid_line":
                _, row, col, cells = a[:4]; cur = 0
                for cell in cells:
                    if len(cell) > 1: cur = cell[1]
                    for _ in range(cell[2] if len(cell) > 2 else 1):
                        grid[row][col] = [cell[0], cur]; col += 1
            elif kind == "grid_scroll":
                _, top, bot, left, right, n, _c = a
                rng = range(top, bot - n) if n > 0 else range(bot - 1, top - n - 1, -1)
                for r in rng: grid[r][left:right] = [list(c) for c in grid[r + n][left:right]]
nvim.ui_attach(cols, rows, rgb=True, ext_linegrid=True)
threading.Timer(1.5, lambda: nvim.async_call(nvim.stop_loop)).start()
nvim.run_loop(None, on_notify)
json.dump({"fg": dflt["fg"], "bg": dflt["bg"],
           "rows": [[[ch, hl.get(i, {})] for ch, i in r] for r in grid]}, open(out, "w"))
nvim.command("qa!", async_=True)
