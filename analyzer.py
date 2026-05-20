from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def analyze_resume(resume_text, job_description):

    texts = [resume_text, job_description]

    vectorizer = CountVectorizer()

    vectors = vectorizer.fit_transform(texts)

    similarity = cosine_similarity(vectors)[0][1]

    score = round(similarity * 100, 2)

    return {
        "match_score": score
    }