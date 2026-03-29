import random

def image_agent(file):
    return {"image_score": random.randint(60, 95)}

def text_agent(file):
    return {"text_score": random.randint(50, 90)}

def decision_agent(image, text):
    final = (image + text) // 2
    verdict = "Fake" if final < 70 else "Real"
    return final, verdict
