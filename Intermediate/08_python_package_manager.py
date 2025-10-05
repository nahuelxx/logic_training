### pip ###
import requests

RAW_URL = "https://raw.githubusercontent.com/nahuelxx/logic_training/main/Intermediate/02_challenges.py"

r = requests.get(RAW_URL, timeout=10)
r.raise_for_status()              # lanza si no es 2xx
print(r.headers.get("content-type"))  # debería ser text/plain
print(r.text)                     # contenido legible del .py

# Si querés guardarlo:
#with open("02_challenges.py", "w", encoding="utf-8") as f:
#    f.write(r.text)
