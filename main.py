from fastapi import FastAPI 
from pydantic import BaseModel 
import pandas as pd 
import random 
from transformers import pipeline
app = FastAPI()

df = pd.read_csv("D:\\edtech_adpative_learning\\edtech_adaptive_learning_dataset.csv")

class form_inp(BaseModel):
    user_id:int
    topic:str
    time_spent:int
    quiz_score:int
    preference:str
    feedback:str
    rating:int

@app.get('/')
def root():
    return {"Hello" : "Welcome"}

# adding the col in csv 
@app.post("/submit")
def form_submit(data:form_inp):
    global df
    new_data = pd.DataFrame([data.dict()])
    df=pd.concat([df,new_data], ignore_index=True)
    df.to_csv("D:\\edtech_adpative_learning\\edtech_adaptive_learning_dataset.csv",index = False)
    return {"Message":"Data Submited"}


# recommendations 
@app.get('/get_recomend/{userid}')
def recomendation(userid:int): # it will accept only integers 
    user = df[df["user_id"] == userid] # checking whetther user is thre are not  
    # df["user_id"] == userid it will give true/false but if y gave df[] ==> then it willg ive that userid 
    if user.empty:
        return {"message":"User Not Found"}
    visited_topics = user["topic"].unique().tolist()
    All_topics = df["topic"].unique().tolist()
    NotVisited = list(set(All_topics) - set(visited_topics)) 

    rec = random.sample(NotVisited,k=min(3,len(NotVisited)))
    return {"recomand":rec}

class Feedback(BaseModel):  # fixed class name
    feedback: str           # fixed field name

@app.post("/feedback")
def feedback_analysis(fb: Feedback):  # also fixed here
    ml = pipeline("sentiment-analysis")
    res = ml(fb.feedback)
    return {"Feedback": res[0]}
