import re
from tempfile import NamedTemporaryFile

import kitty
from kitty.boss import Boss
from kitty.tabs import SpecialWindow
from kitty.window import Watchers
from kittens.tui.handler import result_handler


TRAILER = f'''
You can have up to three markers, 1 2 3.
To define a marker, use a line of the format:

    <color>:<regexp>

for example:

    1:kitty

The easiest way to get case insensitivity is (?i) at the start:

    1:(?i)kitty
'''


def main(args: list[str]) -> str:
    pass


@result_handler(no_ui=True)
def handle_result(args: list[str], result: str, target_window_id: int, boss: Boss) -> None:
    window = boss.window_id_map.get(target_window_id)
    ftype, spec = window.current_marker_spec or ('regex', ())
    if ftype != 'regex':
        boss.show_error('Cannot edit marks', 'Only regex marks are currently supported.')
        return

    class Continuation:
        def __init__(self, boss, window, ftype):
            self._boss = boss
            self._window = window
            self._ftype = ftype
            self.f = NamedTemporaryFile()

        def __call__(self, *args):
            self.f.seek(0)
            content = self.f.read().decode('utf-8')
            self.f.close()
            del self.f

            try:
                newspec = tuple((int(m[1]), m[2])
                                for line in content.splitlines()
                                if (m := re.fullmatch(r'([1-3]):(.*)', line)))
                self._window.toggle_marker(self._ftype, newspec, 0)
            except BaseException as e:
                self._boss.show_error('Cannot edit marks', f'{e}')

    continuation = Continuation(boss, window, ftype)
    watchers = Watchers()
    watchers.on_close = [continuation]

    text = '{}{}'.format(''.join(f'{color}:{regex}\n' for color, regex in spec),
                         ''.join('#{}{}\n'.format(' ' if line else '', line)
                                 for line in TRAILER.splitlines()))
    continuation.f.write(text.encode('utf-8'))
    continuation.f.flush()
    try:
        w1 = boss.active_tab.new_special_window(SpecialWindow(
            ['editor', continuation.f.name],
            watchers=watchers))
    except:
        continuation()
