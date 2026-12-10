import os
import shutil

from gencontent import copy_files_recursive, generate_page


def main() -> None:
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    copy_files_recursive("./static", "./public")
    generate_page("./content/index.md", "./template.html", "./public/index.html")
    generate_page(
        "./content/blog/glorfindel/index.md",
        "./template.html",
        "./public/blog/glorfindel/index.html",
    )
    generate_page(
        "./content/blog/tom/index.md",
        "./template.html",
        "./public/blog/tom/index.html",
    )
    generate_page(
        "./content/blog/majesty/index.md",
        "./template.html",
        "./public/blog/majesty/index.html",
    )
    generate_page(
        "./content/contact/index.md",
        "./template.html",
        "./public/contact/index.html",
    )


if __name__ == "__main__":
    main()
