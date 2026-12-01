# pager-escape

the "why is my shell a pager" escape, automated.

you ssh somewhere and instead of a shell you drop into `more` (or less) with a read-only view. if the pager is actually more, or vim-as-pager, you can escape it: press `v` to open vim, tell vim to use a real shell, spawn one. works whenever the pager binary isn't some hardcoded restricted thing.

this wraps the whole dance in pexpect so you don't have to babysit the prompts:

    ./pager_escape.py some.host 2220 limiteduser --key ./id_rsa --cmd 'cat /etc/hostname'

the tiny pty (3 rows) is on purpose. the pager only prints `--More--` when the text actually overflows, so a normal sized terminal can sit there looking broken. small rows, wide columns, text always overflows.

wrote this while doing overthewire bandit, the level where the shell is more. no spoilers here, this is just the generic technique. notes on the actual levels are over in [bandit-writeups](https://github.com/larpgirl/bandit-writeups)

## when it doesn't work

- the pager is less in readonly mode with no shell escape: dead, try something else
- vim is actually vim in `readonly` mode: still works, `:set shell` isn't blocked by readonly
- the box vets the pager binary: dead

## requires

python3, pexpect (`pip install pexpect`), sshpass only if you auth with a password

MIT
