# TypeScript SDK

```ts
import { PlugforgeClient } from "@plugforge/sdk";

const c = new PlugforgeClient({ baseUrl: "http://127.0.0.1:8000" });
const r = await c.search("scraper");
console.log(r.results);
```
