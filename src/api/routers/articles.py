from fastapi import APIRouter

from ...scrappers import get_top_articles, get_single_article


articles_router = APIRouter(
    prefix="/articles", 
    tags=["articles"]
)


@articles_router.get("/reddit/all", tags=["reddit"])
def get_reddit_articles():
    return get_top_articles()

@articles_router.get("/reddit", tags=["reddit"])
def get_reddit_article(post_id: str):
    return get_single_article(post_id)
