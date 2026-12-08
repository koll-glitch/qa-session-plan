from pathlib import Path
import subprocess
import sys

output = subprocess.check_output([sys.executable, Path(__file__).with_name("progress.py")], text=True)
assert output.strip() == "Готово: 1 из 3", output
print("Проверка пройдена")
