from enum import Enum


def markdown_to_blocks(markdown: str) -> list[str]:
    block_list = []
    block_split = markdown.split("\n\n")

    for block in block_split:
        stripped_block = block.strip()
        if stripped_block == "":
            continue
        block_list.append(stripped_block)

    return block_list


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def block_to_block_type(markdown_block: str):
    if (
        markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### "))
        == True
    ):
        return BlockType.HEADING

    if markdown_block.startswith("```\n") and markdown_block.endswith("```"):
        return BlockType.CODE

    if markdown_block.startswith((">", "> ")):
        split_quote_block = markdown_block.split("\n")
        count = 0
        for quote_block in split_quote_block:
            if quote_block.startswith(">"):
                count += 1
        if count == len(split_quote_block):
            return BlockType.QUOTE

    if markdown_block.startswith("- "):
        split_unordered_list_block = markdown_block.split("\n")
        count = 0
        for list_block in split_unordered_list_block:
            if list_block.startswith("- "):
                count += 1
        if count == len(split_unordered_list_block):
            return BlockType.UNORDERED_LIST

    if markdown_block.startswith("1. "):
        split_ordered_list_block = markdown_block.split("\n")
        count = 1
        if len(split_ordered_list_block) == 1:
            return BlockType.ORDERED_LIST
        for i in range(1, len(split_ordered_list_block)):
            current = split_ordered_list_block[i]
            if current.startswith(f"{i + 1}. "):
                count += 1
        if count == len(split_ordered_list_block):
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
