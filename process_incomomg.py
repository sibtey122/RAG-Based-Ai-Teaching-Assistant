
from urllib import response

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import requests
import numpy as np
import joblib
df = joblib.load('embeddings.joblib')




def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3", 
        "input": text_list
    })
    embedding = r.json()["embeddings"]
    return embedding

def inference(prompt):
      r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2", 
        "prompt": prompt,
        "stream": False
    })
      response = r.json()
      print(response)
      return response
      

incoming_query = input("Enter your query: ")
quetion_embedding = create_embedding([incoming_query])[0]
#print(quetion_embedding)


similarities = cosine_similarity(np.vstack(df['embedding']), [quetion_embedding]).flatten()

#print(similarities)
top_results = 5
max_indx =similarities.argsort()[::-1][0:3]  # Top 3 most similar chunks

#print(max_indx)
new_df = df.loc[max_indx]
 # print(new_df[["title", "number", "text"]])


prompt = f''' I am teaching python. here are video subtitle chunks containing the video title,
 video number, text content of the chunk, start time in seconds and end time in the seconds of the chunk:
{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records")}
----------------------------------
"{incoming_query}"
user asked this questions related to the video chunks , you have to answer where and how
much content is taught in which video  where (in which video and at what timestamp) and guide 
the user to go to that particular video. if user ask unrelated question, tell him you can answer 
questions only related to the video content
'''

with open("prompt.txt", "w") as f:
    
    f.write(prompt)

response = inference(prompt)["response"]
print(response)
with open("response.txt", "w") as f:
    
    f.write(str(response))

#for index, item in new_df.iterrows():
  #print(index, item['title'], item['number'], item['text'], item['start'], item['end'])


