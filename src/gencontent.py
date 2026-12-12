import os
import shutil
from pathlib import Path

from block_markdown import markdown_to_html_node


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


def extract_title(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("no h1 heading")


def generate_page(
    base_path: str, from_path: str, template_path: str, dest_path: str | Path
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as path_file:
        from_path_content = path_file.read()

    with open(template_path, "r") as template_file:
        template_path_content = template_file.read()

    from_path_html_node = markdown_to_html_node(from_path_content)
    from_path_html_node_to_html = from_path_html_node.to_html()
    extracted_title = extract_title(from_path_content)
    template_path_content_replaced = (
        template_path_content.replace("{{ Title }}", extracted_title)
        .replace("{{ Content }}", from_path_html_node_to_html)
        .replace('href="/', f'href="{base_path}')
        .replace('src="/', f'src="{base_path}')
    )
    dest_dir = os.path.dirname(dest_path)

    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as dest_file:
        dest_file.write(template_path_content_replaced)


def generate_pages_recursive(
    base_path: str, dir_path_content: str, template_path: str, dest_dir_path: str
) -> None:
    for item in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, item)
        dest_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(from_path):
            if from_path.endswith(".md"):
                dest_file_path = Path(dest_path).with_suffix(".html")
                generate_page(base_path, from_path, template_path, dest_file_path)
        else:
            generate_pages_recursive(base_path, from_path, template_path, dest_path)
