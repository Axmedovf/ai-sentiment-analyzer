from transformers import pipeline

classifier = pipeline("sentiment-analysis")

result = classifier("I want go to police")

print(result)