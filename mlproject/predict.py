import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# Load dataset
df = pd.read_csv("PhiUSIIL_Phishing_URL_Dataset.csv")

# KEEP ONLY FEATURES DJANGO CAN PRODUCE
keep_cols = [
    "URLLength", "NoOfSubDomain", "IsDomainIP",
    "TLDLegitimateProb", "URLCharProb", "URLSimilarityIndex",
    "ObfuscationRatio", "LetterRatioInURL", "DegitRatioInURL",
    "SpacialCharRatioInURL", "IsHTTPS", "NoOfURLRedirect",
    "NoOfSelfRedirect", "HasTitle", "DomainTitleMatchScore",
    "HasPasswordField", "HasExternalFormSubmit", "HasFavicon",
    "HasDescription", "NoOfJS", "NoOfCSS", "NoOfImage",
    "label"
]

df = df[keep_cols]

# Split features + label
#split the inputs and the target columns
x = df.iloc[: , :-1]
y = df.iloc[: , -1]

# print(list(x.columns))

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=42
)

# Scale inputs
scaler = StandardScaler()
X_train_s = scaler.fit_transform(x_train)
X_test_s = scaler.transform(x_test)

# Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=15,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train_s, y_train)

pred = model.predict(X_test_s)
print("Accuracy:", accuracy_score(y_test, pred))

# Save
pickle.dump(model, open("prediction.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))


# print("FEATURES USED IN TRAINING:")
# print(list(x.columns))

