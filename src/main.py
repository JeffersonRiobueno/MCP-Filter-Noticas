import os
import json
import requests
from fastmcp import FastMCP
from dotenv import load_dotenv
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

load_dotenv()

app = FastMCP("news-filter")

def summarize_text(text: str, sentences_count: int = 2) -> str:
    if not text:
        return ""
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentences_count)
    return " ".join(str(sentence) for sentence in summary)

@app.tool()
def search_news(topic: str) -> str:
    """
    Busca las noticias más recientes sobre un tema usando NewsAPI.
    Devuelve un JSON con las 5 noticias más recientes, incluyendo resúmenes.
    """
    api_key = os.getenv("NEWSAPI_KEY")
    if not api_key:
        return json.dumps({"error": "NEWSAPI_KEY not set"})
    
    url = f"https://newsapi.org/v2/everything?q={topic}&sortBy=publishedAt&apiKey={api_key}&pageSize=5"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        articles = data.get("articles", [])
        # Formato JSON optimizado con resumen
        result = [
            {
                "title": article.get("title", ""),
                "description": article.get("description", ""),
                "summary": summarize_text(article.get("description", "")),
                "url": article.get("url", ""),
                "publishedAt": article.get("publishedAt", ""),
                "source": article.get("source", {}).get("name", "")
            }
            for article in articles
        ]
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

@app.tool()
def search_news_serp(topic: str) -> str:
    """
    Busca noticias usando SerpAPI (Google News).
    Devuelve un JSON con las 5 noticias más recientes, incluyendo resúmenes.
    """
    api_key = os.getenv("SERPAPI_KEY")
    if not api_key:
        return json.dumps({"error": "SERPAPI_KEY not set"})
    
    url = f"https://serpapi.com/search.json?engine=google_news&q={topic}&api_key={api_key}&num=5"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        news_results = data.get("news_results", [])
        # Formato similar con resumen
        result = [
            {
                "title": item.get("title", ""),
                "description": item.get("snippet", ""),
                "summary": summarize_text(item.get("snippet", "")),
                "url": item.get("link", ""),
                "publishedAt": item.get("date", ""),
                "source": item.get("source", {}).get("name", "")
            }
            for item in news_results
        ]
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

if __name__ == "__main__":
    app.run()