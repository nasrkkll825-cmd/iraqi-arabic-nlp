iraqi_words = ["شلون", "هسه", "ماكو", "يمعود", "هواية"]

def is_iraqi(text):
    count = 0
    for word in iraqi_words:
        if word in text:
            count += 1
    return "عراقي" if count >= 1 else "مو عراقي"

sentence = "شلون حالك هسه"
print(is_iraqi(sentence))