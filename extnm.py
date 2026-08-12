from pathlib import Path

# Folder containing the files
folder = Path(r"D:\!!!\dha\S16_dha_OB_NL")

# Prefix for the new filenames
prefix = "S16_dha_OB_NL_F"

# Get all files (sorted alphabetically)
files = sorted([f for f in folder.iterdir() if f.is_file()])

# Rename files
for i, file in enumerate(files, start=1):
    new_name = f"{prefix}{i:04d}{file.suffix}"
    file.rename(folder / new_name)
    print(f"{file.name} -> {new_name}")

print(f"\nRenamed {len(files)} files successfully.")    