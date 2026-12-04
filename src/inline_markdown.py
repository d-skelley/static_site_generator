import re

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        list_split_nodes = old_node.text.split(delimiter)

        if len(list_split_nodes) % 2 == 0:
            raise ValueError("invlid markdown syntax, section not closed")

        for i in range(len(list_split_nodes)):
            if list_split_nodes[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(list_split_nodes[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(list_split_nodes[i], text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple]:
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        list_split_image = extract_markdown_images(old_node.text)

        if len(list_split_image) == 0:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text

        for image_alt, image_link in list_split_image:
            list_split_node = remaining_text.split(f"![{image_alt}]({image_link})", 1)
            remaining_text = list_split_node[1]
            if list_split_node[0] != "":
                split_nodes.append(TextNode(list_split_node[0], TextType.TEXT))
            split_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))

        if len(remaining_text) != 0:
            split_nodes.append(TextNode(remaining_text, TextType.TEXT))
        new_nodes.extend(split_nodes)

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        list_split_link = extract_markdown_links(old_node.text)

        if len(list_split_link) == 0:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text

        for link_alt, link_split in list_split_link:
            list_split_node = remaining_text.split(f"[{link_alt}]({link_split})", 1)
            remaining_text = list_split_node[1]
            if list_split_node[0] != "":
                split_nodes.append(TextNode(list_split_node[0], TextType.TEXT))
            split_nodes.append(TextNode(link_alt, TextType.LINK, link_split))

        if len(remaining_text) != 0:
            split_nodes.append(TextNode(remaining_text, TextType.TEXT))
        new_nodes.extend(split_nodes)

    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
