from pathlib import Path
import gzip,urllib.request,hashlib
url='https://huggingface.co/datasets/mteb/amazon_massive_intent/resolve/main/test/hi.json.gz'
data=gzip.decompress(urllib.request.urlopen(url,timeout=90).read())
assert hashlib.sha256(data).hexdigest()=='2519cc3383c3a52122a4b05429b78ae28d0af5e0435eef77124d9c1671c0934b'
Path('hi.json').write_bytes(data)
