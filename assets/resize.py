from pathlib import Path
import sys
from PIL import Image


def main():
    if len(sys.argv) < 2:
        print("Cách dùng: python resize.py <đường_dẫn_ảnh> [kích_thước]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    size = int(sys.argv[2]) if len(sys.argv) >= 3 else 200

    if not input_path.exists():
        print(f"Không tìm thấy file: {input_path}")
        sys.exit(1)

    output_path = input_path.with_name(f"{input_path.stem}_{size}x{size}{input_path.suffix}")

    with Image.open(input_path) as img:
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(output_path)

    print(f"Đã lưu: {output_path}")


if __name__ == "__main__":
    main()