import paralleldots

class API:

    def __init__(self):
        paralleldots.set_api_key("<YOUR_API_KEY>")  # Set once per process

    @staticmethod
    def sentiment_analysis(text):
        response = paralleldots.sentiment(text)
        return response

    @staticmethod
    def ner_analysis(text):
        response = paralleldots.ner(text)
        entities = []
        if "entities" in response:
            for obj in response["entities"]:
                entities.append({"entity": obj["name"], "label": obj["category"]})
        return {"entities": entities}

    @staticmethod
    def emotion_prediction(text):
        response = paralleldots.emotion(text)
        if "emotion" in response:
            return {"emotion": response["emotion"]}
        else:
            return {"emotion": {}}
