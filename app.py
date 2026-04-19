from fastapi import FastAPI
from pydantic import BaseModel,Field
import joblib
import pandas as pd
#load model
model=joblib.load('churn.pkl')
#fastapi
app=FastAPI()
class Data(BaseModel):
    account_length:int=Field(alias='account length')
    area_code:int=Field(alias='area code')
    international_plan:int=Field(alias='international plan')
    voice_mail_plan:int=Field(alias='voice mail plan')
    number_vmail_messages:int=Field(alias='number vmail messages')
    total_day_minutes:float=Field(alias='total day minutes')
    total_day_calls:int=Field(alias='total day calls')
    total_day_charge:float=Field(alias='total day charge')
    total_eve_minutes:float=Field(alias='total eve minutes')
    total_eve_calls:int=Field(alias='total eve calls')
    total_eve_charge:float=Field(alias='total eve charge')
    total_night_minutes:float=Field(alias='total night minutes')
    total_night_calls:int=Field(alias='total night calls')
    total_night_charge:float=Field(alias='total night charge')
    total_intl_minutes:float=Field(alias='total intl minutes')
    total_intl_calls:int=Field(alias='total intl calls')
    total_intl_charge:float=Field(alias='total intl charge')
    customer_service_calls:int=Field(alias='customer service calls')
    class Config:
           populate_by_name = True
@app.post('/')
def predict(data:Data):
      input_array=data.dict(by_alias=True)
      df=pd.DataFrame([input_array])
      predict=model.predict(df)[0]
      if predict == 1:
        result = 'High risk of customer churn'
      else:
        result = 'Low risk of customer churn'
      return{
            'Prediction':result
      }