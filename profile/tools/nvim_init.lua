vim.opt.rtp:prepend(os.getenv("PLUGIN"))
vim.opt.swapfile = false
vim.o.background = os.getenv("BG")
vim.o.termguicolors = true
vim.cmd("filetype plugin on | syntax on")
vim.o.number = true
vim.o.laststatus = 2
vim.o.cmdheight = 0
vim.o.shortmess = vim.o.shortmess .. "I"
require("rtlbuddy.wave").setup({})
