from retrieval import load_dataset, build_index
from sklearn.metrics.pairwise import cosine_similarity

df = load_dataset()
model, matrix = build_index(df)

for q in ["how to get points?", "what is the highest possible score for badminton?"]:
    scores = cosine_similarity(model.encode([q]), matrix)[0]
    print("\n", q)
    for i in scores.argsort()[::-1][:3]:
        print(round(float(scores[i]), 2), df.iloc[i]["Question"])