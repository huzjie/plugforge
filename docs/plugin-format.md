# 插件清单（manifest）格式

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "a short description",
  "author": "alice",
  "license": "Apache-2.0",
  "keywords": ["search", "tool"],
  "category": "tools",
  "tags": ["productivity"],
  "platforms": ["harness", "generic"],
  "dependencies": { "http-client": "^2.0.0" },
  "entrypoint": "my_plugin:run",
  "signature": "<base64>",
  "public_key": "<base64>"
}
```

- `name`：`[a-z][a-z0-9-_]{1,63}`，全局唯一
- `version`：严格 SemVer 2.0.0
- `entrypoint`：`module:function` 或 `main.js`
- `platforms`：`harness` / `langchain` / `generic` 等
