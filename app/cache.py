# cache-ul este global, dar doar în memorie (nu persistă între rulări)
CACHE = {
    "pow": {},
    "fibonacci": {},
    "factorial": {}
}


def get_from_cache(operation: str, input_data: dict):
    key = _generate_key(input_data)
    return CACHE.get(operation, {}).get(key)


def save_to_cache(operation: str, input_data: dict, result):
    key = _generate_key(input_data)
    if operation in CACHE:
        CACHE[operation][key] = result


def _generate_key(input_data: dict) -> str:
    return str(sorted(input_data.items()))
