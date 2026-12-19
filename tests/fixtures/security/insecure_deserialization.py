# Intentional fixture only. Never import from application runtime.
import pickle

def vulnerable_load(payload):
    return pickle.loads(payload)
