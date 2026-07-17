# Lowercase Script

A small Python utility that renames files and folders within a directory tree to lowercase. This is useful for normalizing names on case-sensitive filesystems or ensuring consistency across mixed-case filenames.

## Usage

1. Place `rename_lowercase.py` in the directory where you want to normalize names, or specify a different path inside the script.
2. Run the script with Python:

```bash
python rename_lowercase.py
```

By default, the script processes the current directory (`.`).

## Behavior

- Renames files and directories to lowercase.
- Skips renames if the target lowercase name already exists.
- Prints each rename operation and any skipped items.

## Notes

- Use with caution on directories where filename collisions may occur when converting to lowercase.
- You can modify the `root_dir` argument in `rename_lowercase.py` if you want to target a different directory.
