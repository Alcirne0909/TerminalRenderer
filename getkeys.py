
import os
import sys
import termios
import tty
import select


def get_key():
    """Blocking read of a single keypress, including arrow keys."""
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == '\x1b':  # escape sequence, likely an arrow key
            ch2 = sys.stdin.read(1)
            ch3 = sys.stdin.read(1)
            if ch2 == '[':
                if ch3 == 'A':
                    return 'up'
                elif ch3 == 'B':
                    return 'down'
            return 'esc'
        elif ch == '\r':
            return 'enter'
        elif ch == 'q':
            return 'q'
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)



def get_key2():
    """Non-blocking key reader. Returns None if no key was pressed."""

    fd = sys.stdin.fileno()

    # Check if a key is available without waiting
    if not select.select([sys.stdin], [], [], 0)[0]:
        return None

    old_settings = termios.tcgetattr(fd)

    try:
        tty.setraw(fd)

        ch = sys.stdin.read(1)

        if ch == '\x1b':
            # Arrow / escape sequence
            if select.select([sys.stdin], [], [], 0.01)[0]:
                ch2 = sys.stdin.read(1)

                if ch2 == '[' and select.select([sys.stdin], [], [], 0.01)[0]:
                    ch3 = sys.stdin.read(1)

                    if ch3 == 'A':
                        return 'up'
                    elif ch3 == 'B':
                        return 'down'
                    elif ch3 == 'C':
                        return 'right'
                    elif ch3 == 'D':
                        return 'left'

            return 'esc'

        if ch == '\r' or ch == '\n':
            return 'enter'

        return ch

    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
