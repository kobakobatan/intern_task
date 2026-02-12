import json
import os
from dotenv import load_dotenv
from google import genai
from fastapi import FastAPI
from pydantic import BaseModel
import logging
import time
from google.cloud import storage

#keyの読み込み
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

#Gemini初期化
client = genai.Client()

#FastAPI作成
app = FastAPI()
@app.get("/health")
def health_check():
    return {"status": "ok"}

#loger設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


#クラス定義
class GetStorage(BaseModel):
    bucket: str
    file: str

class Output(BaseModel):
    summary: str
    answers: list[str]




@app.post("/summarize_qa")
def summarize_and_answer(get: GetStorage):
    start_time = time.time()

    storage_client = storage.Client()

    bucket = storage_client.bucket(get.bucket)
    file = bucket.blob(get.file)
    file_content = file.download_as_text()

    news = json.loads(file_content)
    title = news["title"]
    sentence = news["sentence"]

    length=len(title)+len(sentence)
    if length>=50000:
        sentence=sentence[:50000]
    all_texts = f"{title}\n{sentence}"
    questions = ["When did this happen?", "Why did this happen?", "Who is the most important?"]
    answers=[]

    try:
        summary = client.models.generate_content( 
            model="gemini-2.5-pro",
            contents=f"Summarize the following news article correctly in Romanian in 100~200 words.\n{all_texts}"
        )
        for question in questions:
            length+=len(question)
            answer = client.models.generate_content(
                model="gemini-2.5-pro",
            contents=f"Read the following article, and simply answer the following questions based on the article in Romanian. {question}\n{all_texts}"
        )
            answers.append(answer.text)
        duration = time.time() - start_time
        logger.info(f"処理時間: {duration}秒")
        logger.info(f"入力長: {length}文字")
        return {
            "summary": summary.text,
            "answers": answers
        }
    except Exception as e:
        logger.error("Geminiエラー")