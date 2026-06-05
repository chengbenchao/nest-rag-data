# 巢世界观 RAG 数据

[《巢》](source/worldview-巢-nest.md) — 十层地狱 v5.3 完整世界观数据导出。

## 内容

| 文件 | 说明 |
|------|------|
| `nest-rag-full.json` | ChromaDB 完整导出（27条：10世界观 + 17角色） |
| `source/worldview-巢-nest.md` | 十层地狱 v5.3 完整世界观 |
| `source/worldbuilding-pattern.md` | 世界观协作创作模式 |
| `source/character-card-format.md` | 角色卡格式规范 |
| `scripts/import_to_rag.py` | 一键导入到本地 ai-comic-rag |

## 使用

```bash
# 1. 确保本地 ai-comic-rag 在运行
git clone https://github.com/chengbenchao/nest-rag-data
cd nest-rag-data

# 2. 导入
python3 scripts/import_to_rag.py

# 如果 RAG 不在 localhost:8000
RAG_API=http://192.168.x.x:8000 python3 scripts/import_to_rag.py
```
