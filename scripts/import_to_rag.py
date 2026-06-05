"""巢数据导入脚本 —— 在你的本地 Ubuntu 的 ai-comic-rag 上运行"""
import json, urllib.request, sys, os

# === 配置 ===
RAG_API = os.environ.get('RAG_API', 'http://localhost:8000')
DATA_FILE = os.path.join(os.path.dirname(__file__), 'nest-rag-full.json')

if not os.path.exists(DATA_FILE):
    print(f"ERROR: 找不到数据文件 {DATA_FILE}")
    print("请确保 nest-rag-full.json 与本脚本在同一目录")
    sys.exit(1)

with open(DATA_FILE, 'r', encoding='utf-8') as f:
    data = json.load(f)

items = data['items']
print(f"准备导入 {len(items)} 条巢数据到 {RAG_API}")

success = 0
skipped = 0
failed = 0

for i, item in enumerate(items):
    kb_type = item['kb_type']
    content = item['content']
    
    try:
        req = urllib.request.Request(
            f'{RAG_API}/api/v1/ingest/text',
            data=json.dumps({
                'text': content,
                'kb_type': kb_type,
                'metadata': item.get('metadata', {})
            }).encode(),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        resp = json.loads(urllib.request.urlopen(req, timeout=15).read())
        
        if resp.get('success') or resp.get('code') == 0:
            success += 1
            print(f"  [{i+1}/{len(items)}] OK  {kb_type}: {content[:50]}...")
        elif '重复' in str(resp) or 'duplicate' in str(resp).lower():
            skipped += 1
            print(f"  [{i+1}/{len(items)}] SKIP (重复) {kb_type}")
        else:
            failed += 1
            print(f"  [{i+1}/{len(items)}] FAIL {resp.get('message', resp)}")
    except Exception as e:
        failed += 1
        print(f"  [{i+1}/{len(items)}] ERROR: {e}")

print(f"\n{'='*50}")
print(f"导入完成: 成功 {success} / 跳过 {skipped} / 失败 {failed}")
print(f"目标: {RAG_API}")
