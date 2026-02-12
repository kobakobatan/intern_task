import json
import os
from dotenv import load_dotenv
from google import genai

# 1. 設定読み込み
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# 2. ファイル読み込み
json_open = open("news.json", "r", encoding="utf-8")
json_load = json.load(json_open)

# ★ポイント1: 記事本文を変数に入れておく（何度も使うため）
article_text = f"Title: {json_load['title']}\nBody: {json_load['sentence']}"
questions = ["When did this happen?", "Why did this happen?", "Who is the most important?"]

# 3. クライアント作成
client = genai.Client(api_key=API_KEY)

# --- パターンA: まとめて全部やらせる（今の成功しているやり方） ---
print("--- まとめ出力 ---")
summary = client.models.generate_content(
    model="gemini-2.5-pro", 
    # ★ポイント2: ${} ではなく {} を使う
    contents=f"""
    Summarize the following news article in Romanian in 100~200 words.
    Then, answer the following questions simply in Romanian.
    
    Questions: {questions}
    
    Article:
    {article_text}
    """
)
print(summary.text)

# --- パターンB: QAだけ別でやりたい場合（失敗していた部分の修正版） ---
print("\n--- QA単体出力 ---")
answer = client.models.generate_content(
    model="gemini-1.5-flash", 
    # ★ポイント3: ここでも必ず「article_text」を渡す！
    contents=f"""
    Answer the following questions in Romanian based on the article below.
    
    Questions: {questions}
    
    Article:
    {article_text}
    """
)
print(answer.text)