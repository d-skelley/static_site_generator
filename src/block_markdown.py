def markdown_to_blocks(markdown: str) -> list[str]:
    block_list = []
    block_split = markdown.split("\n\n")

    for block in block_split:
        stripped_block = block.strip()
        if stripped_block == "":
            continue
        block_list.append(stripped_block)

    return block_list
