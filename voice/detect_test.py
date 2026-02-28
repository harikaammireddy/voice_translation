from deep_translator import GoogleTranslator

# try a detection call
sample = "నేను తెలుగులో మాట్లాడుతాను"
try:
    detected = GoogleTranslator(source='auto', target='en').detect(sample)
    print('Detected using detect method:', detected)
except Exception as e:
    print('detect method error', e)

# fallback: use translator to translate to english and inspect something
try:
    res = GoogleTranslator(source='auto', target='en').translate(sample)
    print('Translation to english', res)
except Exception as e:
    print('translate error', e)
