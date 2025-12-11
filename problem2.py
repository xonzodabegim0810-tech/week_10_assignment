def nested_gradebook(raw_scores):
    gradebook = {}
    for name, subject, score in raw_scores:
        if name not in gradebook:
            gradebook[name] = {subject: score}
        gradebook[name][subject] = score
    for name, subjects in gradebook.items():
        print(f"{name}:{subjects}")


raw_scores = [
    ("Alice", "Math", 85),
    ("Bob", "Math", 75),
    ("Alice", "Physics", 90),
    ("Charlie", "History", 88),
    ("Bob", "Physics", 82),
    ("Alice", "History", 92)
]

nested_gradebook(raw_scores)