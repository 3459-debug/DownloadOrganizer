# Download Organizer

A tiny, dependency-free Python tool that sorts files in your Downloads and Desktop into folders by type.

## Start here

Double-click `Run Organizer.bat`. The first run only previews what would be organized. Choose `y` when prompted to apply the moves.

You can also open a terminal in this folder and run:

```powershell
python organizer.py
python organizer.py --move
```

By default, the organizer checks the current Windows user's Desktop and Downloads folders. It only checks files directly inside those folders, never scans their subfolders, and skips folders. If a destination already contains a file with the same name, it adds a number instead of overwriting it.

Supported categories include Images, Documents, Videos, Audio, Archives, Installers, and Other.

## Safety

The normal command is preview-only. `--move` is required to actually move files. This tool does not delete files, upload anything, run in the background, or require extra packages.

## Requirements

Python 3.10 or newer on Windows.