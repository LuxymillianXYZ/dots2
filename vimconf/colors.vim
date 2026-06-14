set termguicolors
set background=dark

let g:gruvbox_enable_italic = 1

" 1. Load the colorscheme first
colorscheme gruvbox

" 2. Force strip the background highlights for transparency
hi Normal guibg=NONE ctermbg=NONE
hi SignColumn guibg=NONE ctermbg=NONE
hi LineNr guibg=NONE ctermbg=NONE
