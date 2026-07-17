import os

def rename_to_lowercase(root_dir="."):
    for root, dirs, files in os.walk(root_dir, topdown=False):
        # Rename files to lowercase
        for name in files:
            old_path = os.path.join(root, name)
            new_name = name.lower()
            new_path = os.path.join(root, new_name)

            if old_path != new_path:
                if os.path.exists(new_path):
                    print(f"⚠️ File skipped (already exists): {new_path}")
                else:
                    os.rename(old_path, new_path)
                    print(f"📄 File renamed: {old_path} → {new_path}")

        # Rename folders to lowercase
        for name in dirs:
            old_path = os.path.join(root, name)
            new_name = name.lower()
            new_path = os.path.join(root, new_name)

            if old_path != new_path:
                if os.path.exists(new_path):
                    print(f"⚠️ Folder skipped (already exists): {new_path}")
                else:
                    os.rename(old_path, new_path)
                    print(f"📁 Folder renamed: {old_path} → {new_path}")

if __name__ == "__main__":
    rename_to_lowercase(".")  # change path if needed