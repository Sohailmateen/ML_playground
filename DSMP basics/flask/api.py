import nlpcloud
def ner(text):

    client = nlpcloud.Client("gpt-oss-120b", "4d696af6bc12dc7a3eb3fc34f4106bcf4ea768aa", gpu=True)
    client.entities(text,searched_entity="programming languages")