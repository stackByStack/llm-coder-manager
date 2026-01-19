SECRET_KEYWORDS = ("TOKEN", "KEY", "SECRET", "PASSWORD")


def mask_value(value: str) -> str:
    if not value or len(value) <= 6:
        return "****"
    return f"{value[:6]}****"


def mask_mapping(data: dict) -> dict:
    masked = {}
    for key, value in data.items():
        if isinstance(value, str) and any(k in key.upper() for k in SECRET_KEYWORDS):
            masked[key] = mask_value(value)
        else:
            masked[key] = value
    return masked
