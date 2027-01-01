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

import builtins

from rednotebook import info


if not hasattr(builtins, "_"):

    def _(string):
        return string


bug_url = info.bug_url
discussion_url = info.discussion_url
commandline_help = info.get_commandline_parser().format_help()

tags = _("Tags")

greeting = _("Hello!")
intro = _(
    "Some example text has been added to help you start and you can erase it whenever you like."
)
# Translators: "Help" -> noun
help_par = _('The example text and more documentation is available under "Help" -> "Contents".')

# Translators: noun
preview = _("Preview")
preview1 = _("There are two modes in RedNotebook, the __edit__ mode and the __preview__ mode.")
preview2 = _("Click on Edit above to see the difference.")
preview_par = " ".join([preview1, preview2])

tags1 = _("Tagging is easy.")
tags2 = _("Just use #hashtags like on twitter.")
tags_par = " ".join([tags1, tags2])

example_entry = _(
    "Today I went to the //pet shop// and bought a **tiger**. "
    "Then we went to the --pool-- park and had a nice time playing "
    'ultimate frisbee. Afterwards we watched "__Life of Brian__".'
)

templates = _("Templates")
temp1 = _("RedNotebook supports templates.")
temp2 = _('Click on the arrow next to the "Template" button to see some options.')
temp3 = _(
    """You can have one template for every day
of the week and unlimited arbitrarily named templates."""
)
temp_par = "\n".join([temp1, temp2, temp3])

# Translators: both are verbs
save = _("Save and Export")
save1 = _(
    "Everything you enter will be saved automatically at regular "
    "intervals and when you exit the program."
)
save2 = _("To avoid data loss you should backup your journal regularly.")
save3 = _('"Backup" in the "Journal" menu saves all your entered data in a zip file.')
save4 = _('In the "Journal" menu you also find the "Export" button.')
save5 = _(
    'Click on "Export" and export your diary to Plain Text, HTML or Latex. '
    "To get a PDF, print the HTML export from your browser or compile the Latex export."
)
save_par = "\n".join([save1, save2, save3, save4, save5])

error1 = _("If you encounter any errors, please drop me a note so I can fix them.")
error2 = _("Any feedback is appreciated.")
error_par = "\n".join([error1, error2])

goodbye_par = _("Have a nice day!")

complete_welcome_text = """\
{greeting} {intro} {help_par}

=== {preview} ===
{preview_par}

=== {tags} ===
{tags_par}

=== {save} ===
{save_par}

{error_par}

{goodbye_par}""".format(**globals())


welcome_day = {"text": complete_welcome_text}

multiple_entries_text = _(
    """\
=== Multiple entries ===
You can add multiple entries to a single day by \
separating your entries with different titles (=== Work ===, === Family ===)."""
)

multiple_entries_example = _(
    """\
=== Work ===
Here goes the first entry. It is about #work.

====================

=== Family ===
Here comes the entry about my #family."""
)

multiple_entries_day = {
    "text": multiple_entries_text + "\n\n" + 20 * "=" + "\n\n" + multiple_entries_example
}

example_content = [welcome_day, multiple_entries_day]

help_text = """
== Layout ==

{preview1} Switch between them with the "Preview" and "Edit" buttons or
<Ctrl> + P. If RedNotebook cannot show the preview in its window, the
button is called "Preview in Browser" and opens your web browser.

The left side shows the calendar, the search box and the clouds.


== Format ==

Entries can contain formatted text like this:

{example_entry}

RedNotebook uses [txt2tags https://txt2tags.org] markup. The editor
highlights it while you type, and the "Format" menu applies it to the
selected text. To see how this help was written, look at its
[source source.txt].

|| Markup                  | Result                                   |
| ``**bold**``             | **bold**                                 |
| ``//italic//``           | //italic//                               |
| ``__underlined__``       | __underlined__                           |
| ``--struck through--``   | --struck through--                       |
| ""``monospace``""        | ``monospace``                            |
| ``= Title =``            | Title (up to five "=" for smaller titles) |
| ``+ Title +``            | Numbered title                           |
| ``- item``               | Bullet list item                         |
| ``+ item``               | Numbered list item                       |
| ``====================`` | Horizontal line                          |
| ``% comment``            | Line hidden in preview and exports       |

A blank line starts a new paragraph. For a line break, end the line with
two backslashes (``\\\\``) or press <Ctrl> + Return. Indent list items to
nest them, and end lists with two blank lines:

```
- First item
  - Indented item
- Two blank lines end the list


```

More markup:

- **Verbatim text:** Surround text with two backquotes (`) on each side.
  For a block, put three backquotes on their own lines before and after it.
- **Unparsed text:** Markup between two pairs of double quotes is not
  interpreted: ""**not bold**"".
- **Raw text:** Text between two pairs of single quotes is copied
  unchanged into exports, e.g., ``''<font color="red">Red</font>''`` for
  HTML or ``''$a^2$''`` for LaTeX.
- **Formulas:** Write ``$$x^2 + y^2 = z^2$$`` or ``\\[x^2 + y^2 = z^2\\]``
  for display math and ``\\(x^2\\)`` for inline math like \\(x^2\\).
  Formulas appear in the preview and in LaTeX exports.


== Hashtags ==

{tags_par} Hashtags are highlighted in the text and listed in the cloud.
Click on a hashtag in the cloud to see all days that use it.


== Images, files and links ==

The "Insert" menu adds pictures, links to files and websites, lists,
titles, lines and the current date at the cursor position. You can
insert several pictures at once and set their width in pixels. To change
the width later, edit the number after the question mark in the picture
markup.

Inserted files are only linked, not copied into your journal. If you
keep files in your journal directory, you can link to them with paths
relative to it (e.g., ``[""pictures/holiday"".jpg]``). Then your backups
include them, too.

Links to directories have to be typed manually:
``[Home ""file:///home/""]`` becomes [Home ""file:///home/""].


== Entry references ==

To link to another day, write its date in square brackets, like
[2019-02-14]. To name the link, put the name before the date
(``[name YYYY-MM-DD]``): [Today 2019-02-14] was a good day.


== {templates} ==

{temp_par}

The weekday templates are the files 1.txt (Monday) to 7.txt (Sunday) in
the template directory. Clicking "Template" inserts the template of the
current weekday. Every ``$date$`` in a template is replaced by the
current date, using the date format from the preferences.


== Search ==

Type into the search box on the left (<Ctrl> + F) to search while you
type. Click on a result to jump to that day. The newest results come
first. Click on the "Date" column header to change the order.

The search ignores case and finds text, dates (e.g., 2014, 2014-01 or
2014-01-19) and hashtags. Combining hashtags and text only searches the
days with all these hashtags: "#work meeting" finds the days tagged
#work that mention "meeting". To list all entries, search for "-".

When a search has results, a "Replace" field appears below the search
box. Type the new text and press Enter to replace the search text in all
entries.


== Clouds ==[clouds]

The clouds on the left show your most frequent hashtags and words. Click
on one to search for it. The clouds are updated whenever the journal is
saved. The word cloud leaves out links, file names and words with four
letters or less.

To hide a word, right-click on it or add it to the "Exclude from cloud"
list in the preferences. To show a short word, add it to the "Include
small words in cloud" list. Both lists accept
[regular expressions https://docs.python.org/3/library/re.html], so
escape special characters with a backslash (e.g., 3\\.50\\?). Excluding
.* hides all words and hashtags.

The "Tags in cloud" option limits the number of hashtags in the cloud.
Set it to 0 to hide all hashtags.


== Spell check ==

Turn spell checking on and off with "Edit" -> "Spell Check" (F7). To
change the language, right-click on the text in edit mode and choose it
from the "Languages" submenu. Spell checking needs the pyenchant library
(``python3-enchant`` on Debian and Ubuntu).

=== Custom dictionaries on Windows ===

+ Download the Hunspell files (.aff and .dic) for your language, e.g.,
  from https://github.com/wooorm/dictionaries. Aspell dictionaries don't
  work.
+ Copy both files into ``<RedNotebook Dir>\\share\\enchant\\myspell``.
  Rename files with generic names like index.aff and index.dic first
  (e.g., to es.aff and es.dic).
+ Restart RedNotebook and choose the language as described above.


== Preferences ==

The preferences ("Edit" -> "Preferences" or <Ctrl> + <Alt> + P) let you
change the fonts and date formats, configure the clouds, switch between
edit and preview mode automatically, and turn off search-as-you-type and
automatic indentation.


== Save and backup ==

RedNotebook saves your journal every 10 minutes and when you quit. You
can also save it with <Ctrl> + S.

To avoid data loss, back up your journal regularly with "Journal" ->
"Backup", which saves it to a zip file. RedNotebook reminds you when
your last backup is more than a week old. The backup only contains your
journal directory, so back up linked files stored elsewhere separately.


== Export ==

"Journal" -> "Export" (<Ctrl> + E) exports your journal to plain text,
HTML or LaTeX. You can export all days, the visible day, a range of days
or the selected text, choose between text and tags, and only export days
with certain tags.

To get a PDF, open the HTML export in your browser and print it to a
PDF file, or convert the LaTeX export.

In LaTeX exports, links need the full path including the protocol, e.g.,
http://wikipedia.org instead of wikipedia.org and
file:///home/sam/file.txt instead of /home/sam/file.txt.

=== Convert LaTeX to PDF ===

On Linux, install texlive-latex-base and texlive-latex-recommended (and
maybe texlive-latex-extra). Then run:

```
pdflatex your-rednotebook-export.tex
makeindex your-rednotebook-export
pdflatex your-rednotebook-export.tex
```

The last two commands add an index of tags. On Windows, you can use
[MiKTeX https://miktex.org] with an editor like
[TeXnicCenter https://www.texniccenter.org]. LaTeX editors such as
[Kile https://apps.kde.org/kile/] also make it easier to fix errors.


== Synchronize across computers ==[sync]

Save your journal in a synchronized folder, e.g., with
[Dropbox https://www.dropbox.com] or [Syncthing https://syncthing.net],
or sync the journal directory (default: "$HOME/.rednotebook/data/") with
your own server, e.g., with [Unison https://github.com/bcpierce00/unison]
or ``rsync``. On Linux, you can also connect to a server in your file
manager (in GNOME Files: "Other Locations") and then choose a folder on
it in the "New", "Open" and "Save As" dialogs.

Close RedNotebook on one computer before you open the journal on
another one. RedNotebook cannot merge changes made on two computers at
the same time.

=== Dual boot ===

To use your journal from several operating systems on one computer, save
it with "Journal" -> "Save As" in a directory that all systems can
access and open it with "Journal" -> "Open" on the other systems. To
share settings and templates as well, set ``userDir`` in the file
files/default.cfg in the RedNotebook directory.


== Portable mode ==

In portable mode, RedNotebook keeps its configuration, templates and log
file in the application directory instead of your home directory and
remembers the journal path relative to the application directory. To
activate it, set ``portable=1`` in files/default.cfg in the application
directory. To run RedNotebook from a USB drive on Windows, install it
into a directory on the drive and activate portable mode.


== Keyboard shortcuts ==

|| General              |                         |
| Show help             | <Ctrl> + H              |
| Save                  | <Ctrl> + S              |
| Search                | <Ctrl> + F              |
| Switch edit/preview   | <Ctrl> + P              |
| Undo / Redo           | <Ctrl> + Z / <Ctrl> + Y |
| Export                | <Ctrl> + E              |
| Spell check           | F7                      |
| Fullscreen            | F11                     |
| Preferences           | <Ctrl> + <Alt> + P      |
|| Navigation           |                         |
| Go back one day       | <Ctrl> + PageUp         |
| Go forward one day    | <Ctrl> + PageDown       |
| Go to today           | <Alt> + Home (Pos1)     |
|| Insert               |                         |
| Insert link           | <Ctrl> + L              |
| Insert date/time      | <Ctrl> + D              |
| Insert line break     | <Ctrl> + Return         |
|| Format               |                         |
| Bold                  | <Ctrl> + B              |
| Italic                | <Ctrl> + I              |
| Monospace             | <Ctrl> + M              |
| Underline             | <Ctrl> + U              |
| Strikethrough         | <Ctrl> + K              |
| Clear format          | <Ctrl> + R              |

The menus show more shortcuts.


== Encryption ==

RedNotebook does not encrypt your journal. To protect it, encrypt your
whole disk: most Linux distributions offer this during installation,
Windows has BitLocker and macOS has FileVault. Alternatively, keep your
journal in an encrypted folder, e.g., with
[VeraCrypt https://www.veracrypt.fr].


== Themes and dark mode ==

RedNotebook follows your system theme. To force a dark theme, set the
environment variable GTK_THEME to Adwaita-dark (on some systems,
Adwaita:dark or HighContrastInverse):

- **Linux:** Start RedNotebook with ``GTK_THEME=Adwaita-dark rednotebook``
  or add ``export GTK_THEME=Adwaita-dark`` to your shell profile. In GNOME
  Tweaks, you can also set "Appearance" -> "Legacy Applications" to
  Adwaita-dark (HighContrastInverse on Debian 13 and newer).
- **Flatpak:** Run
  ``flatpak override --user --env=GTK_THEME=Adwaita-dark app.rednotebook.RedNotebook``
  or add the variable in
  [Flatseal https://flathub.org/apps/com.github.tchx84.Flatseal].
- **Windows:** Add GTK_THEME as a user environment variable (see
  "Language" below).


=== Other themes on Windows ===

Copy a GTK 3 theme, e.g., FlatStudioDark from
[FlatStudio https://www.gnome-look.org/p/1013733/], into
``<RedNotebook Dir>\\share\\themes``. Then replace the theme name in
``<RedNotebook Dir>\\etc\\gtk-3.0\\settings.ini``:

```
[Settings]
gtk-theme-name=FlatStudioDark
```

Alternatively, set the GTK_THEME environment variable to the theme name.
This changes the theme of all GTK applications, though.


== Tips ==
{multiple_entries_text}

=== Week numbers ===

To show week numbers in the calendar and in exports, close RedNotebook
and set ``weekNumbers=1`` in $HOME/.rednotebook/configuration.cfg.

=== Language ===

RedNotebook uses your system language. To choose another one, set the
environment variable LANGUAGE to a
[language code https://en.wikipedia.org/wiki/List_of_ISO_639_language_codes]
(e.g., de or de_DE):

- **Linux:** Start RedNotebook with ``LANGUAGE=de_DE.utf8 rednotebook``.
  LC_CTYPE sets the default spell checking language, LC_TIME the language of
  dates and LC_ALL both.
- **Windows:** Search for "environment variables" in the Start menu,
  open "Edit environment variables for your account" and add the user
  variable LANGUAGE. Then restart RedNotebook.


=== Statistics ===

"Journal" -> "Statistics" shows word counts and other numbers for your
journal and the selected day.


== Command line options ==

```
{commandline_help}
```


== Data format ==

A journal is a directory of plain text files, one per month, named
<year>-<month>.txt (e.g., 2010-05.txt). The directory name is the name
of the journal. The files contain [YAML https://yaml.org] like this:

```
24: {{text: "This is a normal text entry."}}
25:
  Ideas: {{"Invent Anti-Hangover machine": null}}
  text: "This is another text entry, shown in the main text area."
```

The keys are day numbers. Each day maps "text" to its entry and can have
further keys for categories, which map entries to null. Categories are an
older alternative to hashtags and are edited in the tags pane, which is
hidden by default. To show it, close RedNotebook and set
``showTagsPane=1`` in the configuration file.


== Questions and bugs ==

Ask questions and give feedback in the [discussions {discussion_url}]
and report bugs in the [issue tracker {bug_url}]. If you don't know how
to use these sites, a simple mail is equally fine.
""".format(**globals())
