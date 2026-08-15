# from transformers import pipeline

# # Load a pretrained sentiment analysis model
# sentiment_analyzer = pipeline("sentiment-analysis")


# def analyze_text(text: str):
#     result = sentiment_analyzer(text)

#     return {
#         "label": result[0]["label"],
#         "score": result[0]["score"]
#     }

from transformers import pipeline


MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model=MODEL_NAME
)


def analyze_text(text: str) -> dict:
    result = sentiment_analyzer(text)[0]

    return {
        "label": result["label"],
        "score": result["score"]
    }