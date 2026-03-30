import os
import zlib
import shutil
import sys

def crc32_of_file(path):
    """Return CRC32 of a file."""
    buf_size = 65536
    crc = 0
    with open(path, "rb") as f:
        while True:
            chunk = f.read(buf_size)
            if not chunk:
                break
            crc = zlib.crc32(chunk, crc)
    return crc & 0xFFFFFFFF


def collect_crc_in_subdirs(root, ignore_dir="_dupes"):
    """Collect CRC32 values of all files in subdirectories."""
    crc_set = set()

    for dirpath, dirnames, filenames in os.walk(root):
        if ignore_dir in dirnames:
            dirnames.remove(ignore_dir)

        if dirpath == root:
            continue

        for filename in filenames:
            full_path = os.path.join(dirpath, filename)
            try:
                crc_set.add(crc32_of_file(full_path))
            except Exception as e:
                print(f"Cannot read {full_path}: {e}")

    return crc_set


def main(ext):
    root = os.getcwd()
    dupes_dir = os.path.join(root, "_dupes")

    if not os.path.exists(dupes_dir):
        os.makedirs(dupes_dir)

    crc_subdirs = collect_crc_in_subdirs(root)

    for filename in os.listdir(root):
        if not filename.lower().endswith("." + ext.lower()):
            continue

        full_path = os.path.join(root, filename)

        if os.path.isdir(full_path):
            continue

        try:
            file_crc = crc32_of_file(full_path)
        except Exception as e:
            print(f"Cannot read {full_path}: {e}")
            continue

        if file_crc in crc_subdirs:
            print(f"DUPLICATE: {filename} -> moving to _dupes")
            shutil.move(full_path, os.path.join(dupes_dir, filename))
        else:
            print(f"UNIQUE: {filename}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <extension_without_dot>")
        sys.exit(1)

    main(sys.argv[1])
