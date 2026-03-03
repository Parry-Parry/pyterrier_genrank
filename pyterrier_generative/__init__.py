"""Compatibility facade for the pyterrier-generative namespace transition."""

from rerank import LLMReRanker, PointwiseReranker, Rank1Reranker

GenerativeRanker = LLMReRanker
StandardRanker = LLMReRanker

__version__ = "0.0.26"

__all__ = [
    "GenerativeRanker",
    "StandardRanker",
    "LLMReRanker",
    "PointwiseReranker",
    "Rank1Reranker",
]
