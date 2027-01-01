# -----------------------------------------------------------------------
# Copyright (c) 2008-2024 Jendrik Seipp
#
# RedNotebook is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# RedNotebook is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program.  If not, see <https://www.gnu.org/licenses/>.
# -----------------------------------------------------------------------

import time

from gi.repository import Gdk, GLib, Gtk


MAX_WAIT_SECONDS = 1.0
WINDOW_CLASS = "loading-journal"


class SplashWindow:
    """
    Small window that is shown while the journal is loaded.

    Title and window class differ from the main window, so that tools and
    window rules looking for the main window don't find this one.
    """

    def __init__(self):
        self._drawn = False

        title = _("Loading journal")
        self.window = Gtk.Window(title=title)
        self.window.set_decorated(False)
        self.window.set_resizable(False)
        self.window.set_skip_taskbar_hint(True)
        self.window.set_type_hint(Gdk.WindowTypeHint.SPLASHSCREEN)
        self.window.set_position(Gtk.WindowPosition.CENTER)

        label = Gtk.Label()
        label.set_markup(f"<big>{title} ...</big>")
        for set_margin in (label.set_margin_start, label.set_margin_end):
            set_margin(48)
        for set_margin in (label.set_margin_top, label.set_margin_bottom):
            set_margin(28)
        frame = Gtk.Frame()
        frame.add(label)
        self.window.add(frame)

    def _on_after_paint(self, _frame_clock):
        # The first frames may be empty, because the window isn't visible yet.
        if self.window.get_mapped():
            self._drawn = True

    def show(self):
        """Show the window and wait until it is drawn, as loading blocks the main loop."""
        # Wayland uses the program name as window class.
        program_name = GLib.get_prgname()
        GLib.set_prgname(WINDOW_CLASS)
        # Keep the startup notification of the launcher for the main window.
        Gtk.Window.set_auto_startup_notification(False)
        try:
            self.window.set_wmclass(WINDOW_CLASS, WINDOW_CLASS)
            self.window.realize()
            # Don't use the "draw" signal, because it requires pycairo.
            self.window.get_frame_clock().connect("after-paint", self._on_after_paint)
            self.window.show_all()
            self._process_events(MAX_WAIT_SECONDS, lambda: self._drawn)
            # Make sure that the drawn content reaches the screen.
            self._process_events(0.05, lambda: False)
        finally:
            Gtk.Window.set_auto_startup_notification(True)
            GLib.set_prgname(program_name)

    def _process_events(self, max_seconds, finished):
        end = time.monotonic() + max_seconds
        while not finished() and time.monotonic() < end:
            if not Gtk.main_iteration_do(False):
                time.sleep(0.005)

    def close(self):
        self.window.destroy()
