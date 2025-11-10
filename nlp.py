import json
import re

# Load FAQs and answers from a JSON file (expand as needed)
with open("faq_data.json") as f:
    FAQ_DATA = json.load(f)

def get_bot_response(message):
    message = message.lower()
    # Very simple matching; can use more advanced NLP later
    for faq in FAQ_DATA:
        if re.search(faq["intent"], message):
            return faq["answer"]
    return "Sorry, I couldn't find an answer. Please contact college support."