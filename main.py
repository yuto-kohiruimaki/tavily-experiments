from tavily import TavilyClient
from pprint import pprint
from dotenv import load_dotenv
import os
import json
from datetime import datetime
from pathlib import Path

load_dotenv()

# 環境変数からAPIキーを取得
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is not set.")

# クライアントを生成
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

# 検索クエリ
query = "Liberty Data Design株式会社"

# 検索クエリを実行
response = tavily_client.search(query)

pprint(response)

# 出力フォルダを作成
output_dir = Path("tavily_outputs")
output_dir.mkdir(exist_ok=True)

# ファイル名加工
timestamp = datetime.now().strftime("%m%d%H%M%S")
safe_query = query.replace("/", "_").replace("\\", "_").replace(":", "_").replace("*", "_").replace("?", "_").replace('"', "_").replace("<", "_").replace(">", "_").replace("|", "_")
filename = f"{safe_query}_{timestamp}.json"
filepath = output_dir / filename

# JSONファイルに保存
with open(filepath, "w", encoding="utf-8") as f:
    json.dump(response, f, ensure_ascii=False, indent=2)

print(f"\n✅ Response saved to: {filepath}")
