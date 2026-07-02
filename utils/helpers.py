def get_direction_label(direction: str) -> str:
    labels = {
        "dir_uz_en": "🇺🇿 Uzbek → English 🇬🇧",
        "dir_en_uz": "🇬🇧 English → Uzbek 🇺🇿",
    }
    return labels.get(direction, "Unknown")
