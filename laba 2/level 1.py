def split_words(text: str) -> list[str]:
    cleaned = "".join(map(lambda char: char if char.isalnum() else " ", text.lower()))
    return cleaned.split() 
