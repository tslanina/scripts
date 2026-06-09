import os
import zlib
import zipfile
from collections import defaultdict

OUTPUT_FILE = "romlist_crc.txt"
DUPES_FILE = "dupes.txt"
EXT_CFG = "extensions.cfg"

def load_whitelist():
    if not os.path.isfile(EXT_CFG):
        return None
    wl = set()
    with open(EXT_CFG, "r", encoding="utf-8") as f:
        for line in f:
            ext = line.strip().lower()
            if ext and ext.startswith("."):
                wl.add(ext)
    return wl if wl else None

def crc32_of_file(path):
    buf_size = 65536
    crc = 0
    with open(path, "rb") as f:
        while True:
            data = f.read(buf_size)
            if not data:
                break
            crc = zlib.crc32(data, crc)
    return crc & 0xFFFFFFFF

def process_zip(zip_path, out_lines, crc_map, whitelist):
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            for info in z.infolist():
                if info.is_dir():
                    continue
                ext = os.path.splitext(info.filename)[1].lower()
                if whitelist is not None and ext not in whitelist:
                    continue
                crc = info.CRC
                full_zip_path = os.path.abspath(zip_path)
                line = f"{crc:08X};{full_zip_path}"
                out_lines.append(line)
                crc_map[crc].append(full_zip_path)
    except Exception as e:
        print(f"[ZIP ERROR] {zip_path}: {e}")

def main():
    whitelist = load_whitelist()
    out_lines = []
    crc_map = defaultdict(list)

    for root, dirs, files in os.walk("."):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if whitelist is not None and ext not in whitelist:
                continue

            full_path = os.path.abspath(os.path.join(root, name))

            if ext == ".zip":
                process_zip(full_path, out_lines, crc_map, whitelist)

            try:
                crc = crc32_of_file(full_path)
                line = f"{crc:08X};{full_path}"
                out_lines.append(line)
                crc_map[crc].append(full_path)
            except Exception as e:
                print(f"[FILE ERROR] {full_path}: {e}")

    out_lines.sort(key=lambda x: os.path.basename(x.split(";", 1)[1]).lower())

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))

    with open(DUPES_FILE, "w", encoding="utf-8") as f:
        for crc, paths in crc_map.items():
            if len(paths) > 1:
                f.write(f"{crc:08X}\n")
                for p in paths:
                    f.write(f"\t{p}\n")
                f.write("\n")

    print("Done.")

if __name__ == "__main__":
    main()
