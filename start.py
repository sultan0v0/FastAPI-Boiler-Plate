from pathlib import Path

env_file = Path(".env")
template_file = Path(".env.template")

if not env_file.exists():
    if template_file.exists():
        env_file.write_bytes(template_file.read_bytes())
        print(f"[OK] {env_file} успешно скопирован")
    else:
        print(f"[ERR] {template_file} отсутствует")
