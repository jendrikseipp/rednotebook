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
On the left, you find the calendar, the search box and the word clouds.
The main text field on the right shows the entry of the selected day.

{preview1} Press <Ctrl> + P to switch between the two modes. In the
preferences, you can let RedNotebook switch automatically: days with text
are then shown in preview mode and empty days in edit mode. If RedNotebook
cannot show the preview inside its window, the button is called "Preview in
Browser" and opens the preview in your web browser.


== Text ==
The main text field is the container for your normal diary entries like this one:

{example_entry}


== Format ==

As you see, the text can be formatted **bold**, //italic//, --struck through--
and __underlined__. The editor highlights this markup while you type. As a
convenience, you can also select some text and use the "Format" button or
its keyboard shortcuts (see below).

A blank line starts a new **paragraph**. Two backslashes (``\\\\``) at the
end of a line or <Ctrl> + Return result in a **newline**.

To see the result, switch to preview mode. You can also see how this text
was formatted by looking at its [source source.txt].

**Lists** can be created by using the following syntax, if you use "+"
instead of "-" you can create a **numbered list**:

```
- First Item
  - Indented Item
- Do not forget two blank lines after a list


```


== Hashtags ==
{tags_par}

Hashtags are highlighted in the text and listed in the tag cloud on the
left. Click on a hashtag in the cloud to see all days that use it.


== Images, Files and Links ==

RedNotebook lets you insert images, files and links into your entries.
To do so, select the appropriate option in the "Insert" menu above the
main text field. The text will be inserted at the current cursor
position. You can insert several pictures at once and optionally set
their width in pixels. To change the width later, edit the number after
the question mark in the picture markup.

Note that the things you insert are only linked to, but not copied into
your journal directory. If you move files into your journal directory,
you can link to them with paths relative to that directory (e.g.,
``[""pictures/holiday"".jpg]``). This way, they are also included in
your backups.

With the "Insert" menu you cannot insert **links to directories** on
your computer. Those can be inserted manually however
(``[Home ""file:///home/""]`` becomes [Home ""file:///home/""]).


== Entry references ==

You can reference days in your journal by simply writing the date in
[YYYY-MM-DD] format. A date like [2019-02-14] will be rendered as a clickable
link in preview mode.

Alternatively, you can name your references. For example,

  ``[Today 2019-02-14] was a good day.``

will be shown as

  [Today 2019-02-14] was a good day.


== {templates} ==

{temp_par}
The files 1.txt to 7.txt in the template directory correspond to the
templates for each day of the week, from Monday (1.txt) to Sunday
(7.txt). The current weekday's template will be filled into the text
area when you click on "Template". In the menu next to the "Template"
button, you can insert your named templates, edit them, edit this
weekday's template and create new templates.

When a template is inserted, every occurrence of ``$date$`` is replaced
by the current date. You can set the date format in the preferences.


== Search ==

On the left you find the search box (<Ctrl> + F). By default,
RedNotebook searches while you type. Click on a day in the search
results to jump to it. The newest results are shown first. Click on the
"Date" column header to change the order.

The search ignores case. You can search for text, dates (e.g., 2014,
2014-01, 2014-01-19) and hashtags. If you combine hashtags and text, the
text is only searched in the days that have all these hashtags. For
example, "#work meeting" finds all days tagged with #work that contain
the word "meeting".

**Replace:** When a search has results, a "Replace" field appears below
the search box. Type the new text there and press Enter to replace the
search text in all entries of your journal.


== Clouds ==[clouds]

The clouds on the left show the hashtags and words that you use most
often. Click on a word or hashtag to search for it. The clouds are
refreshed whenever the journal is saved. Links and file names are not
included.

If a word appears in the cloud that you don't want to see there,
right-click on it and select to hide it. Alternatively, you can open the
preferences and add the word to the "Exclude from cloud" list. Words with
four letters or less are not shown, unless you add them to the "Include
small words in cloud" list. [Regular expressions
https://docs.python.org/3/library/re.html] are allowed in both lists.
If you want to hide words with special characters, you can escape them
with a backslash: 3\\.50\\?

You can limit the number of hashtags in the cloud with the "Tags in
cloud" option. If this option is set to 0, no hashtags are displayed.

You can **hide the word cloud** by adding the regular expression .* to
the "Exclude from cloud" list. This will filter out all words.


== Spellcheck ==

RedNotebook supports spellchecking your entries. This feature needs the
pyenchant library (``python3-enchant`` on Debian and Ubuntu).
Spellchecking can be turned on and off with "Spell Check" in the "Edit"
menu (F7).

You can select the spellchecking language by right-clicking on the main
text area (in edit mode) and choosing it from the submenu "Languages".

=== Adding custom dictionaries under Windows ===

Use Hunspell dictionaries (not Aspell) with RedNotebook on Windows:

+ Download the desired language files (.aff and .dic) from a Hunspell source, e.g., https://github.com/wooorm/dictionaries.
+ Place both files into <RedNotebook Dir>\\share\\enchant\\myspell\\.
+ Restart RedNotebook and pick the language via right-click → Languages in the editor.


Notes:
- You do not need prezip-bin or Aspell on Windows.
- If multiple dictionaries use generic names (like index.aff / index.dic),
  rename the files before copying so they are unique (e.g., es.aff / es.dic, es_PE.aff / es_PE.dic).


== Options ==

Make sure you check out the customizable options in the preferences
dialog ("Edit" -> "Preferences" or <Ctrl> + <Alt> + P). There you can,
for example, change the fonts and the date format, turn off searching
while you type and automatic indentation, configure the clouds and let
RedNotebook switch between edit and preview mode automatically.


== Save ==

{save1}
{save2}
{save3}

Automatic saving happens every 10 minutes, and you can save manually
with <Ctrl> + S. If your last backup is more than a week old,
RedNotebook reminds you to make a new one when it starts.

The backup only contains your journal directory. As explained in
"Images, Files and Links" above, images and files that you insert are
only linked to, but not copied into your journal directory. If they are
stored somewhere else, you need to back them up separately.


== Export ==

{save4}
{save5}

The export assistant lets you export all days, the visible day, a range
of days or the selected text. You can include the text, the tags or both,
and only export the days that have certain tags.

For compiling the Latex export with ``pdflatex``, see "Convert Latex
output to PDF" below.

**Latex caveats**

Make sure to type all links with the full path including the protocol:

- http://www.wikipedia.org or http://wikipedia.org
  (--wikipedia.org--, --\"""www.wikipedia.org\"""--)
- file:///home/sam/myfile.txt (--/home/sam/myfile.txt--)


== Synchronize across multiple computers ==[sync]

Syncing RedNotebook with a remote server is easy. You can either use a
cloud service like Dropbox or save your journal to your own server.

=== Dropbox ===

If you have a [Dropbox https://www.dropbox.com] account, you can just
save your journal in a subdirectory of the Dropbox folder in your home
directory. Alternatives to Dropbox, which give you complete control over
your where your data is stored, include
[Syncthing https://syncthing.net].

=== Directly save to remote FTP or SSH server ===

With Linux you can have your journal directory on a remote server. To
use the feature you have to connect your computer to the remote server.
In the GNOME file manager, click on "Other Locations" and enter the
server address under "Connect to Server". Be sure to add a bookmark for
the server. The next time you open RedNotebook you will find your
server in the "New", "Open" and "Save As" dialogs. There you can select
a new folder on the server for your journal.

=== External sync with remote server ===

If you have your own server, you might want to try
[Unison https://github.com/bcpierce00/unison] or ``rsync``. To sync or
backup your journal you have to sync your journal folder (default is
"$HOME/.rednotebook/data/") with a folder on your server.

Whichever method you use, close RedNotebook on one computer before you
open the journal on another one. RedNotebook cannot merge changes that
were made on two computers at the same time. Be sure to backup your data
regularly if you plan to save your content remotely.

=== Dual boot ===

Using RedNotebook from multiple operating systems on the same computer
is also possible. Save your journal with "Journal->Save As" in a
directory all systems can access. Then on the other systems you can
open the journal with "Journal->Open".

Optionally, you can also **share your settings** and templates. The
relevant setting is found in the file "rednotebook/files/default.cfg".
There you can set the value of ``userDir`` to the path where you want
to share your settings between the systems.


== Portable mode ==

RedNotebook can be run in portable mode. In this mode, the template
directory, the configuration and the log file are saved in the
application directory instead of in the home directory. Additionally,
the path to the last opened journal is remembered relatively to the
application directory.

To use RedNotebook on a flash drive on Windows, run the installer and
select a directory on your USB drive as the installation directory.
You probably don't need the "Start Menu Group" and Desktop icons in
portable mode.

To **activate portable mode**, change into the files/ directory and in
the default.cfg file set portable=1.


== Convert Latex output to PDF ==

RedNotebook can't export directly to PDF. Besides printing the HTML
export from your browser, you can export your journal to Latex and
convert the result to PDF. Here is how you do it:

=== Linux ===

For the conversion on Linux you need some extra packages:
texlive-latex-base and texlive-latex-recommended. Maybe you also need
texlive-latex-extra. Those contain the pdflatex program and are
available in the repositories of most Linux distros.

You can convert the .tex file to PDF by using the following commands:

```
pdflatex your-rednotebook-export.tex
makeindex your-rednotebook-export
pdflatex your-rednotebook-export.tex
```

If you omit the last two commands, your PDF won't have an index of tags.

If you run into any problems during the conversion, the easiest way to
solve them is to install a latex editor (e.g. [Kile
https://apps.kde.org/kile/]) and do the conversion with it. That way
you can see the errors right away and get rid of them by editing the
file.

=== Windows ===

You can open an exported Latex file with Texniccenter and convert it to
PDF with MikTex. Visit www.texniccenter.org and www.miktex.org for the
programs and instructions. Basically, you have to download both
programs, open the .tex file with Texniccenter and select "Build
Output" from the "Output" menu. The program will then create the PDF in
the same directory.


== Keyboard shortcuts ==

|| General              |                        |
| Show help             | <Ctrl> + H             |
| Save                  | <Ctrl> + S             |
| Search                | <Ctrl> + F             |
| Switch edit/preview   | <Ctrl> + P             |
| Undo / Redo           | <Ctrl> + Z / <Ctrl> + Y |
| Export                | <Ctrl> + E             |
| Spellcheck            | F7                     |
| Fullscreen            | F11                    |
| Preferences           | <Ctrl> + <Alt> + P     |
|| Navigation           |                        |
| Go back one day       | <Ctrl> + PageUp        |
| Go forward one day    | <Ctrl> + PageDown      |
| Go to today           | <Alt> + Home (Pos1)    |
|| Insert               |                        |
| Insert link           | <Ctrl> + L             |
| Insert date/time      | <Ctrl> + D             |
| Insert line break     | <Ctrl> + Return        |
|| Format               |                        |
| Bold                  | <Ctrl> + B             |
| Italic                | <Ctrl> + I             |
| Monospace             | <Ctrl> + M             |
| Underline             | <Ctrl> + U             |
| Strikethrough         | <Ctrl> + K             |
| Clear format          | <Ctrl> + R             |

You can find more shortcuts in the menus in the main menu bar.


== Encryption ==

RedNotebook does not encrypt your journal itself. The easiest way to
protect your diary and all other personal files is to encrypt your
whole disk. Most Linux distributions offer this during installation,
Windows has BitLocker and macOS has FileVault. This is especially useful
for laptop users, because their computers are more likely to be stolen.
If you encrypt your disk, all RedNotebook data will be encrypted, too.

Alternatively, you can use e.g. [VeraCrypt https://www.veracrypt.fr] to
create an encrypted folder and put your journal files in there.


== Dark Mode ==

RedNotebook follows your system's theme settings by default. Here are
platform-specific instructions for enabling dark mode:

=== Linux (GNOME/GTK environments) ===

On most modern Linux distributions with GNOME, you can enable dark mode
for GTK applications like RedNotebook:

+ **Using GNOME Tweaks (recommended):**
  - Install ``gnome-tweaks`` if not already installed
  - Open GNOME Tweaks
  - Navigate to "Appearance"
  - Change "Legacy Applications" to:
    - "Adwaita-dark" (older systems)
    - "HighContrastInverse" (Debian 13/Trixie and newer)
  - Restart RedNotebook
+ **Using environment variables:**
  - Set ``GTK_THEME=Adwaita:dark`` or ``GTK_THEME=Adwaita-dark``
  - Start RedNotebook from terminal: ``GTK_THEME=Adwaita-dark rednotebook``
  - Or add to your shell profile to make it permanent


=== Flatpak installations ===

For RedNotebook installed via Flatpak:

+ Install Flatseal (a permissions manager for Flatpak)
+ Open Flatseal
+ Navigate to "All Applications" (global settings)
+ In the "Environment" section, add: ``GTK_THEME=Adwaita-dark``
+ Restart RedNotebook


Alternatively, you can use the command line:
``flatpak override --user --env=GTK_THEME=Adwaita-dark``

=== General method (all platforms) ===

You can force dark mode by setting the GTK_THEME environment variable:

- **Linux/macOS:** ``export GTK_THEME=Adwaita-dark``
- **Windows:** Set GTK_THEME=Adwaita-dark in system environment variables


Note: The exact theme name may vary depending on your system. Common
dark theme names include: Adwaita-dark, Adwaita:dark, HighContrastInverse.


== Appearance on Windows ==

You can use a GTK3 compatible theme to change the appearance of your
RedNotebook installation. Once you find a GTK3 compatible theme, copy
the theme into ``<RedNotebook Dir>\\share\\themes``, e.g.,
``C:\\Program Files (x86)\\RedNotebook\\share\\themes`` and then edit
``C:\\Program Files (x86)\\RedNotebook\\etc\\gtk-3.0\\settings.ini`` to
comment out the current theme setting and add your own.

For example, for using the [FlatStudio https://www.gnome-look.org/p/1013733/]
theme, download the ``*.tar.gz``
file and extract it. Out of the four themes -- FlatStudio,
FlatStudioDark, FlatStudioLight, FlatStudioGray -- pick one of the
folders (e.g., FlatStudioDark) and copy it into
``<RedNotebook Dir>\\share\\themes``. Then edit
``etc\\gtk-3.0\\settings.ini`` so it looks similar to this:

```
[Settings]
# gtk-theme-name=win32
gtk-theme-name=FlatStudioDark
```

Finally, relaunch RedNotebook.


Alternative 1: set GTK_THEME=FlatStudioDark in user environment variables.
This overrides the theme set in ``settings.ini`` and persists even after
reinstalling RedNotebook. However, this might change the theme of every GTK
application on Windows.

Alternative 2: set GTK_THEME=FlatStudioDark in the
[application shortcut ""https://stackoverflow.com/a/34769146/1176315""] as follows:

```
C:\\Windows\\System32\\cmd.exe /c "SET GTK_THEME=FlatStudioDark&& ^
START /D ^"C:\\Program Files (x86)\\RedNotebook^" rednotebook.exe"
```

Then set application to ``Run: Minimized`` (in application shortcut properties).
This also overrides the theme set in ``settings.ini``. This won't affect any other
app but it does change the shortcut icon to a cmd icon, as expected.



== Tips ==
{multiple_entries_text}

=== Week numbers ===

If you'd like to see the week numbers in the calendar, you can set the
value of weekNumbers to 1 in the configuration file. This file normally
resides at $HOME/.rednotebook/configuration.cfg.

=== Language ===

To change the language on **Linux**, use the environment
variables LANGUAGE, LC_CTYPE and/or LC_TIME:

- LANGUAGE sets the language for the interface (i.e., text on buttons, menus, etc.).
- LC_CTYPE sets the language for the spell checker.
- LC_TIME sets the language for the date strings (weekday names, month names, etc.).


The environment variable LC_ALL sets both LC_CTYPE and LC_TIME simultaneously.
For example, to have a German interface, start a terminal and call
``LANGUAGE=de_DE.utf8 rednotebook``.

On **Windows**, set or create the LANGUAGE environment variable with the
desired language code (e.g., de, de_DE or de_DE.UTF-8):

+ Open the Start menu, search for "environment variables" and select
  "Edit environment variables for your account".
+ Under "User variables", click on "New".
+ Enter LANGUAGE as the variable name and your
  [language code ""https://en.wikipedia.org/wiki/List_of_ISO_639_language_codes""]
  as the value.
+ Restart RedNotebook.


=== Titles ===

You can insert titles into your post by adding "="s around your title
text. = My Title = is the biggest heading, ===== My Title ===== is
the smallest heading. A title line can only contain the title, nothing
else.

Numbered titles can be created by using "+" instead of "=". ""+ My
Title +"" produces a title like "1.", +++++ My Title +++++ produces a
title like 0.0.0.0.1

=== Math Formulas ===

RedNotebook supports mathematical formulas that render in preview (via MathJax)
and in LaTeX exports:

**Display math** (centered on its own line):
- ``$$x^2 + y^2 = z^2$$``
- ``\\[x^2 + y^2 = z^2\\]``


**Inline math** (within text):
- ``\\(x^2\\)`` produces inline math like \\(x^2\\)


=== Raw Formatting (export-only) ===

Sometimes you want content that is only inserted into LaTeX (or raw HTML in
other exports) and not rendered by the preview engine. For this, surround the
raw snippet with two single quotes:

||   Text                  |   Output (preview)                     |
| ``''<font color="red">Red</font>''`` | ''<font color="red">Red</font>'' |
| ``''$a^2$''``            | ''$a^2$'' (''a<sup>2</sup>'' only appears formatted in LaTeX export) |

=== Verbatim text (Preserve format) ===

To insert preformatted text preserving newlines and spaces, you can
use the backquotes (`). Use 2 backquotes for inline insertions and 3
backquotes if you want to insert a whole paragraph.
For paragraphs be sure to put the backquotes on their own line.

Two examples (have a look at the [source source.txt] to see how it's
done):

To install rednotebook use ``sudo apt-get install rednotebook``.

```
class Robot:
    def greet(self):
        print("Hello World")

robot = Robot()
robot.greet()
```

=== Unparsed text ===

Formatting commands inside two pairs of "" are not interpreted (""**not
bold**"").

=== Comments ===

Comments can be inserted after percent signs (**%**). They will not be
shown in the preview and the exports. The % has to be the first
character on the line.

=== List of all entries ===

To get a list of your entries search for "-". You can sort the
resulting list chronologically by clicking on the "Date" column header.

=== Statistics ===

"Journal" -> "Statistics" shows the number of words, entries and other
statistics for your whole journal and for the selected day.


== Command line options ==

```
{commandline_help}
```


== Data format ==

The content of a RedNotebook journal is saved in a directory with many
files, not just one file. The directory name is used as a name for the
journal.

In the directory there are several files all conforming to the naming
scheme <year>-<month>.txt (e.g. 2010-05.txt). Obviously these files
correspond to months (e.g. May 2010).

Each month file contains plain text for the days of that month.
The text is actually [YAML https://yaml.org] markup. Without the
(unnecessary) python directives the files look like this:

```
24: {{text: "This is a normal text entry."}}
25:
  Ideas: {{"Invent Anti-Hangover machine": null}}
  text: "This is another text entry, shown in the main text area."
```

As you can see, the data format uses a dictionary (hashmap) for storing
the information. The outer dictionary has the day numbers as keys and
the day content as values. The day values consist of another
dictionary. It can have a key "text" whose value will be inserted in
the main content area. Additionally there can be multiple other keys
that stand for the categories that belong to that day. Each category
contains a dictionary mapping category entries to the null value.
Categories are an older alternative to hashtags. They are edited in the
tags pane on the right, which is hidden by default. To show it, set
``showTagsPane=1`` in the configuration file.

In summary the data format is a hierarchy of dictionaries. This way the
format can be easily extended if the need for that arises.

All textual content can be formatted with https://txt2tags.org markup.


== Questions ==

If you have any questions or comments, feel free to post them in the
[discussions {discussion_url}] or contact me directly.


== Bugs ==

There is no software without bugs, so if you encounter one please drop
me a note. This way RedNotebook can get better, not only for you, but
for all users.

Bug reports should go [here {bug_url}],
but if you don't know how to use that site, a simple mail is equally
fine.

""".format(**globals())
