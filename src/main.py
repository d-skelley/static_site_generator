import os
import shutil


def copy_files_recursive(source_dir: str, dest_dir: str) -> None:
    if not os.path.exists(dest_dir):
        os.mkdir(dest_dir)

    for entry in os.listdir(source_dir):
        from_path = os.path.join(source_dir, entry)
        dest_path = os.path.join(dest_dir, entry)
        print(f" * {from_path} -> {dest_path}")
        if os.path.isfile(from_path):
            shutil.copy(from_path, dest_path)
        else:
            copy_files_recursive(from_path, dest_path)


def main() -> None:
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    copy_files_recursive("./static", "./public")


if __name__ == "__main__":
    main()
