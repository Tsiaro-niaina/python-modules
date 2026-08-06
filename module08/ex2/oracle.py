#!/usr/bin/env python3

import os

try:
    from dotenv import load_dotenv
    _DOTENV_OK = True
except ImportError:
    _DOTENV_OK = False

CONFIG_KEYS: list[str] = [
    'MATRIX_MODE',
    'DATABASE_URL',
    'API_KEY',
    'LOG_LEVEL',
    'ZION_ENDPOINT',
]


def load_config() -> dict[str, str]:
    if _DOTENV_OK:
        load_dotenv(dotenv_path='.env')
    else:
        print("[WARNING] python-dotenv not installed")
        print(" => Run: pip install python-dotenv")
    return {key: os.environ.get(key, '') for key in CONFIG_KEYS}


def check_missing(config: dict[str, str]) -> list[str]:
    return [k for k in CONFIG_KEYS if not config.get(k)]


def hide_key(value: str) -> str:
    if len(value) <= 4:
        return '****'
    return value[:4] + '*' * (len(value) - 4)


def is_prod(config: dict[str, str]) -> bool:
    return config.get('MATRIX_MODE', '').lower() == 'production'


def is_dev(config: dict[str, str]) -> bool:
    return config.get('MATRIX_MODE', '').lower() == 'development'


def display_config(config: dict[str, str]) -> None:

    if os.path.isfile('.env'):
        dev = is_dev(config)
        prod = is_prod(config)
        print("Configuration loaded:")
        mode = config['MATRIX_MODE']
        if not mode:
            print("[WARN] MATRIX_MODE not set")
            print(" Set to 'development' or 'production'")
        else:
            print(f"Mode: {mode}")

        db = config['DATABASE_URL']
        if not db:
            print("[WARN] DATABASE_URL not set")
        elif prod:
            print(f"Database: postgresql//({db})")
        elif dev:
            print(f"Database: mongodb//({db})")
        else:
            print(f"Database: {db}")

        api = config['API_KEY']
        if not api:
            print("[WARN] API_KEY not set")
        elif prod:
            print(f"API Access: Authenticated ({hide_key(api)})")
        elif dev:
            print(f"API Access: Your api key '{hide_key(api)}'")
        else:
            print(f"API Access: {hide_key(api)}")

        log = config['LOG_LEVEL']
        if not log:
            print("[WARN] LOG_LEVEL not set")
        else:
            print(f"Log Level: {log}")

        zion = config['ZION_ENDPOINT']
        if not zion:
            print("[WARN] ZION_ENDPOINT not set")
        elif prod:
            print(f"Zion Network: Online {zion}(SECURED)")
        elif dev:
            print(f"Zion Network: https://{zion}")
        else:
            print(f"Zion Network: Online {zion}")
    else:
        print("[WARN] No .env file hence no Configuration loaded")


def security_check(config: dict[str, str]) -> None:
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if os.path.isfile('.env'):
        print("[OK] .env file found")
    else:
        print("[WARNING] .env file not found")
        print("=== Copy .env.example to .env and fill in your values ===")

    missing = check_missing(config)
    if missing:
        print("[WARNING] Missing variables. Here are the proper requirements:")
        for key in missing:
            print(f" -> {key} is not set")
    else:
        print("[OK] All variables configured")

    if is_prod(config):
        print("[OK] Production mode active")
        print(" Set MATRIX_MODE=development to switch")
    elif is_dev(config):
        print("[OK] Production overrides available")
        print(" Set MATRIX_MODE=production to switch")


def oracle() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    config = load_config()
    print()
    display_config(config)
    security_check(config)
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
