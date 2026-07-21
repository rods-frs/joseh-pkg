import spacy
import logging
import re
from core.error_handler import NLPError, InvalidCommand, NoNounDetected

nlp_logger = logging.getLogger("NLP")

def init_models(CAT_MODEL_PATH='/usr/local/lib/josehpkg/core/nlp/joseh_pkg_cat_v1', NER_MODEL_PATH='/usr/local/lib/josehpkg/core/nlp/joseh_pkg_ner_v1'):
    nlp_logger.debug("Starting init of the NLP models")
    try:
        global cat_model 
        global ner_model 
        cat_model = spacy.load(CAT_MODEL_PATH)
        ner_model = spacy.load(NER_MODEL_PATH)
        nlp_logger.debug("All models initialized!")
    except Exception as e:
        raise NLPError(f"Failed to start the models: {e}")

def get_intent(text):
    nlp_logger.debug("Getting the user intention")
    try:
        doc = cat_model(text)
        for intent, score in doc.cats.items():
            if score >= 0.5:
                nlp_logger.debug(f"Intent recognized: {intent}")
                detected_intent = intent
        if not detected_intent:
            raise InvalidCommand("The user command was not recognized")
            return ""
        else: return detected_intent
    except InvalidCommand:
        raise
    except Exception as e:
        pass

def detect_noun_name(text):
    nlp_logger.debug(f"Detecting the noun in the phrase: {text}")
    detected_name = ""
    try:
        doc = ner_model(text)
        for ent in doc.ents:
            detected_name = ent.text
            nlp_logger.debug(f"Detected noun: {detected_name}")
            return detected_name
        if not detected_name: 
            raise NoNounDetected(f"No nouns were detected in the phrase {text}")
    except NoNounDetected:
        raise
    except Exception as e:
        raise NLPError(f"Failed to detect the noun: {e}")