import pyperclip
from datetime import datetime

d = datetime.now()
stamp = f"{d.day:02d}.{d.month:02d}.{d.year}"
pyperclip.copy(stamp)
