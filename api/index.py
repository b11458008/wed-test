from flask import Flask,request,render_template
import urllib
import json
app_Flash(_name_)
@app.route('/')
def home():
  return render_template("form.html")

@app.route('/decision',methods=['GET','POST'])
def descision():
  data={"Inputs":{"input1":[{"Pregnancise":request.values['p1'],"glocose":request.values['p2'],"glocose":request.values['p3'],"glocose":request.values['p4'],"glocose":request.values['p5'],"Outcome":1}]},"GlobelParameters":{}}
  body=str.encode(json.dumps(data))
  url='http://78e7aa04-731a-4fc9-9d33-1b8ebe7c6806.eastasia.azurecontainer.io/score'
  api_key='X7O9dxxHHZTXXxEfdlcyb4EezMuWMIXF'


  headers={'content-Type':'application/json','Authorization':('Bearer '+api_key)}
  req=urllib.request.Request(url, body, headers)

  htmlstr="<html><body>"
  try:
    response=urllib.request.urlopen(req)
    result=json.loads(response.read())
    htmlstr=htmlstr + "according to your input datas the result is:"
    htmlstr=htmlstr + str(result['Resolts']['WebServiceOutput0'][0]['Scored Labels'])
  except urllib.error.HTTError as error:
    print("The request failed with status code: " + str(error.code))
    print(error.info())
  htmlstr=htmlstr+"</html></body>"
  return htmlstr  
