# Edit Kitty marks

[Kitty][kitty] is a fast GPU-based terminal emulator.

[kitty]: https://sw.kovidgoyal.net/kitty


This kitten attempts to be a nicer UI for marks.


## What are marks?

In short, marks are a way to highlight text
that matches certain patterns.
See <https://sw.kovidgoyal.net/kitty/marks/> for the details.


## What is the built-in UI for marks?

If you know your highlight patterns beforehand,
you can bind keys in your config to instantly mark them:

```
map f1 toggle_marker text 1 ERROR
```

Alternatively, you can bind a command
that will ask you for marker definitions and apply them:

```
map f1 create_marker
```

When you press that, Kitty presents you with a modal query
and provides a history of definitions that you used recently.


## What’s wrong with that?

* Both `toggle_marker` and `create_marker`
  accept and apply the *complete* definition for all three markers.
  If you applied a `text 1 ERROR` marker before,
  and then think ‘well let’s keep that and also do a `text 2 WARNING`’,
  you have to repeat yourself: `text 1 ERROR 2 WARNING`.
* The marker definition string is whitespace-separated.
  If you want a pattern that includes a space, you need to quote it.
  If you forget, Kitty throws a parse error at you.
* If you want multiple patterns for the same marker color,
  you need to specify a regular expression using the alternative operator `|`.
  I always forget which particular abbreviation Kitty uses — `regex` or `regexp`.
  (The correct answer is `regex`.
  If you misspell, Kitty throws a parse error at you.)
* The query that `create_marker` displays appears as an overlay,
  hiding the original content.


## What does this kitten bring to the table?

When you activate this kitten,
it will take the currenly defined markers from the current window,
write them into a temporary file
and pop up a text editor in an adjacent window.
After you edit, save, and exit the editor,
the kitten will parse the modified definitions
and re-apply them to the window.

* The syntax for the editor is line-based
  so whitespace in the patterns needs no quoting.
* No keywords, just the marker color (`1` `2` `3`), a colon and the regex.
* The editor is non-modal. You can see the original window and interact with it.

```
1:ERROR
2:WARNING|INFO
```


## Which editor?

This kitten looks for an executable named `editor` in your search path.
On Debian-based distributions, it is likely to find `/usr/bin/editor`
which is a symlink that you can reconfigure by typing `sudo select-editor`.


# Version compatibility policy

This was developed on Kitty 0.32.2
because that’s what is packaged in Ubuntu 24.04
which is the current LTS release at the time of this writing.

If this breaks on later Kitty versions,
patches will be accepted, as long as they preserve backward compatibility.


# Installation

* Copy or symlink `edit_marks.py`
  into your Kitty configuration directory
  (`~/.config/kitty`).

* Edit your `kitty.conf` to add a key shortcut.

* Restart Kitty or reload the config.


# Configuring shortcuts

```
map kitty_mod+f7 kitten edit_marks.py
```
