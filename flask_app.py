from flask import Flask,request,render_template
from google import genai
import os
from dotenv import load_dotenv
api_key = os.getenv("API_KEY")
load_dotenv()
app=Flask(__name__)
client = genai.Client(api_key=api_key)
load_dotenv()

@app.route('/',methods=['GET','POST'])
def finance():
    if request.method=='GET':
        return render_template('input.html')
    elif request.method=='POST':
        income_source=request.form['income_source']
        income=request.form['income']
        age=request.form['age']
        goal=request.form['goal']
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"My income source is {income_source} and my monthly income is {income}Rs.My age is {age}.My goal is {goal} for every month.So generate a detailed and personalised financial plan for me.Mandatorily give me the Output in HTML format."
        )
        return render_template('result.html',response=response.text)

if __name__ == '__main__':
    app.run(debug=True)



