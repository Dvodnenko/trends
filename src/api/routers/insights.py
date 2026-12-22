from fastapi import APIRouter

from ...scrappers import get_single_article
from ...services.analyzer import AnalyzerService


insights_router = APIRouter()


@insights_router.post("/insights/analyze")
def analyze(post_id: str):
    service = AnalyzerService()
    r_article = get_single_article(post_id=post_id)
    insights = service.analyze_popularity(r_article, save=True)
    return insights
