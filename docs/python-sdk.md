# Python SDK

```python
from plugforge.sdk import PlugforgeClient

c = PlugforgeClient(base_url="http://127.0.0.1:8000", token="...")
c.health()
c.search("scraper")
c.scan("import os; os.system('rm -rf /')")
```
