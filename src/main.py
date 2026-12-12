import os
import shutil
import sys

from gencontent import copy_files_recursive, generate_pages_recursive


def main() -> None:
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"
    if os.path.exists("./docs"):
        shutil.rmtree("./docs")
    copy_files_recursive("./static", "./docs")
    generate_pages_recursive(base_path, "./content", "./template.html", "./docs")


if __name__ == "__main__":
    main()
