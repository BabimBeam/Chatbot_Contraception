
from flask import Flask,  flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys
#import pandas as pd

app = Flask(__name__)

# ข้อมูลเนื้อหาของหน้า Memomate (แก้ไขข้อความ/สถานะ/รูปภาพได้ที่ memomate_data.py)
from memomate_data import MEMOMATE

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Woraphon"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


# ---------------------------------------------------------------
# Memomate – AI Contraception Counselor  (Project showcase page) ----
# ---------------------------------------------------------------
@app.route("/ChatbotContraception")
def chatbot_contraception():
    return render_template("ChatbotContraception.html", memomate=MEMOMATE)

# ---- code พี่ --------------------------------------------------------------------
@app.route('/receive_get', methods=['GET']) 
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name') 
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'
# ------------------------------------------------------------------------------

if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5002)#host='localhost' = run on internet ,port=5001

