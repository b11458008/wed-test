from flask import Flask,request,render_template
import urllib
import json
app_Flash(_name_, template_folder=os.path.join(os.path.dirname(_file_),'templates'))

@app.route('/')
@app.route('/api/index.py')
@app.route('/api')
@app.route('/api/')
def home():
  return render_template("form.html")
@app.route('/decision',methods=['GET','POST'])
@app.route('/aip/decision',methods=['GET','POST'])
def descision():
  data={"Inputs":{"input1":[{"Weight":request.values['p1'],"High":request.values['p2'],"Sugar":request.values['p3'],"Skin":request.values['p4'],"Blood":request.values['p5'],"Outcome":1}]},"GlobelParameters":{}}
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
