

from flask import Flask, render_template ,redirect,  request , session 
import  random
app = Flask(__name__)
app.secret_key='keep it secret , keep it safe'



@app.route('/')
def index():
    if 'number' not in session:
     session['number'] = random.randint(1, 100)
     session['attempts']=0 
    return render_template ('index.html')



@app.route('/guess',methods=['POST'])
def guess():
   number = int(request.form['number'])
   if number < 1 or number > 100 :
      return render_template('index.html', result = 'invalid')
   session['attempts']+=1
   if number < session['number'] : 
      return  render_template ('index.html', result='low') 
   elif number > session['number'] : 
      return render_template ('index.html', result='high')
   else : 
      return render_template ('index.html', result='correct')

   

@app.route('/reset')
def reset():
   session.clear()
   return  redirect('/')
   
   

    
if __name__ == "__main__":
    app.run(debug=True)
    