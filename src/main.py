import os
import shutil
import sys

from gencontent import copy_files_recursive, generate_pages_recursive


def main() -> None:
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"
    if os.path.exists("./doc"):
        shutil.rmtree("./doc")
    copy_files_recursive("./static", "./doc")
    generate_pages_recursive(base_path, "./content", "./template.html", "./doc")


if __name__ == "__main__":
    main()
