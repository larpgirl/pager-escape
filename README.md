# pager-escape

ssh somewhere, land in `more` instead of a shell? this walks the escape for you:
v -> vim -> :set shell=/bin/sh -> :sh, wrapped in pexpect.

    ./pager_escape.py host 2220 user --key id_rsa --cmd 'id'

pty is tiny on purpose, the pager has to overflow or you never see --More--.

MIT
