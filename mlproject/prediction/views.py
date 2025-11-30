from django.shortcuts import render
import pandas as pd
import numpy as np
import pickle
import urllib.parse
import tldextract
import re

model = pickle.load(open("prediction.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))




def extract_features(url):

    parsed = urllib.parse.urlparse(url)
    ext = tldextract.extract(url)

    letters = sum(c.isalpha() for c in url)
    digits = sum(c.isdigit() for c in url)
    specials = sum(not c.isalnum() for c in url)
    length = len(url)

    return {
        "URLLength": length,
        "NoOfSubDomain": len(ext.subdomain.split(".")) if ext.subdomain else 0,
        "IsDomainIP": 1 if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", ext.domain) else 0,
        "TLDLegitimateProb": 0.0,  
        "URLCharProb": 0.0,                  
        "URLSimilarityIndex": 0.0,           
        "ObfuscationRatio": specials / length if length > 0 else 0,
        "LetterRatioInURL": letters / length if length > 0 else 0,
        "DegitRatioInURL": digits / length if length > 0 else 0,
        "SpacialCharRatioInURL": specials / length if length > 0 else 0,
        "IsHTTPS": 1 if parsed.scheme == "https" else 0,
        "NoOfURLRedirect": 0,                
        "NoOfSelfRedirect": 0,
        "HasTitle": 0,
        "DomainTitleMatchScore": 0,
        "HasPasswordField": 0,
        "HasExternalFormSubmit": 0,
        "HasFavicon": 0,
        "HasDescription": 0,
        "NoOfJS": 0,
        "NoOfCSS": 0,
        "NoOfImage": 0
    }



def home(request):
    return render(request, "home.html")


def predict(request):
    if request.method == "POST":
        try:
            url = request.POST.get("url")  


            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            feats = extract_features(url)
            df = pd.DataFrame([feats])
            scaled = scaler.transform(df)
            pred = model.predict(scaled)[0]
            result = "Phishing" if pred == 0 else "Legitimate"

            return render(request, "home.html", {
                "url": url,
                "result": result
            })

        except Exception as e:
            return render(request, "home.html", {"error": str(e)})

    return render(request, "home.html")



