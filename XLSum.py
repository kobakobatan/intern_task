from transformers import AutoTokenizer, AutoModelForSeq2SeqLM # モデルクラスを追加
import json
import os
import time

# 1. ファイル読み込み（ここは元のまま）
json_open = open("news_1.json", "r", encoding="utf-8")
json_load = json.load(json_open)
article_text = f"Title: {json_load['title']}\nBody: {json_load['sentence']}"

# 【テスト用ダミーデータ】（実行確認のため仮置きしています。実際は↑のコードを使ってください）
#article_text = "Title: SpaceX Launches Starship\nBody: SpaceX successfully launched its massive Starship rocket on Thursday. It is the most powerful rocket ever built."
start_time = time.time()
model_checkpoint = "csebuetnlp/mT5_multilingual_XLSum"

# 2. モデルとトークナイザーの準備
tokenizer = AutoTokenizer.from_pretrained(model_checkpoint)
model = AutoModelForSeq2SeqLM.from_pretrained(model_checkpoint) # ★ここを追加

# 3. 入力の作成（return_tensors="pt" が重要）
# PyTorchのテンソル形式で返すように指定します
inputs = tokenizer(
    article_text, 
    return_tensors="pt", 
    truncation=True, 
    padding="max_length"
)

# 4. 要約の生成 (Generate)
# モデルに入力IDを渡し、要約となるトークンIDを生成させます
summary_ids = model.generate(
    input_ids=inputs["input_ids"],
    max_length=84,    # 要約の最大長
    num_beams=4,      # ビームサーチの数（精度向上）
    early_stopping=True
)

# 5. デコード (Decode)
# 数字（ID）を人間が読めるテキストに戻します

summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
duration = time.time() - start_time

print("--- Generated Summary ---")
print(summary)
print(f"処理時間:{duration}")