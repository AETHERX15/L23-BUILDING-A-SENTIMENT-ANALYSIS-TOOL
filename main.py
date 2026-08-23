from config import HF_API_KEY
import requests
MODEL = "sentence-transformers/all-MiniLM-L6-v2"
URL = f"https://router.huggingface.co/hf-inference/models/{MODEL}"
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}
TH = 0.72
def similarity(a,b):
    response=requests.post(URL,headers=HEADERS,json={"inputs":{"source_sentence":a,"sentences":[b]}})
    if not response.ok:
        raise Exception(response.text)
    return response.json()[0]

def compare(a,b):
    score=similarity(a,b)
    results="duplicates" if score >=TH else"differnt"
    print("similarity",score)
    print(results)

while True:
    s1=input("Enter The First Sentence")
    if s1=="Exit":
        break
    s2=input("Enter The Second Sentence")
    if s2=="Exit":
        break
    compare(s1,s2)