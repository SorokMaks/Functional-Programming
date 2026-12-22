def top_word(freq: dict[str, int]) -> Optional[str]:
    ranked = sorted(freq, key=lambda word: (-freq[word], word))
    return ranked[0] if ranked else None
