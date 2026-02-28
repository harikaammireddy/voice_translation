import requests

# simple hello translation
resp = requests.post('http://127.0.0.1:5000/translate', json={'text':'hello','language':'es'})
print('Hello->Spanish', resp.status_code)
print(resp.text)

# Telugu sentence to Tamil
te_sentence = "నేను తెలుగులో మాట్లాడుతాను"  # I speak in Telugu
resp2 = requests.post('http://127.0.0.1:5000/translate', json={'text': te_sentence, 'language': 'ta'})
print('Telugu->Tamil', resp2.status_code)
print(resp2.text)

# test Kannada and Malayalam with an English sentence (since I don't have sample scripts here)
eng = "This is a test"
resp3 = requests.post('http://127.0.0.1:5000/translate', json={'text': eng, 'language': 'kn'})
print('English->Kannada', resp3.status_code)
print(resp3.text)
resp4 = requests.post('http://127.0.0.1:5000/translate', json={'text': eng, 'language': 'ml'})
print('English->Malayalam', resp4.status_code)
print(resp4.text)
