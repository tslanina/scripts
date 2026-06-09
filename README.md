# scripts
Various (python) scripts

- bin2db.py - converts binary file into txt  db $xx  (z80 asm)

- block.py - finds files with incorrect block-aligned sizes

- bmp2html.py - converts all *.bmp files into *.png and create a simple "gallery" (html)

- dupes.py - scans files in current directory, caclulate crc32 and move duplicates into subdir 'duped' 

- mover.py - organizes all files in the current directory into subfolders named by their starting character

- rename.py - scans files (with given extension) in current directory, detect non-ascii names and rename them

- renamer.py - renames and sanitizes filenames with a given extension in the current directory (uses hardcoded list of valid characters)

- updater.py - moves top-level files to _dupes if their CRC32 matches any file found in subdirectories

- scancrc32/scancrc32.py - scans directories, filters files using extensions.cfg, computes CRC32 (including ZIP contents), outputs a sorted list and reports duplicate CRCs