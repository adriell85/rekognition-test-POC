import base64
import re

_data_url_re = re.compile(r'^data:image/(png|jpeg|jpg);base64,', re.IGNORECASE)

def b64_to_bytes(data: str) -> bytes:
    if _data_url_re.match(data):
        data = _data_url_re.sub('', data)
    return base64.b64decode(data)
