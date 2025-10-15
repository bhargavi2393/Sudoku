from flask import Flask, session, redirect, url_for, request, render_template
from hard import puzzleh,solutionh
from medium import puzzlem,solutionm
from easy import puzzlee,solutione
from flask_mysqldb import MySQL



app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '2393'
app.config['MYSQL_DB'] = 'sudoku'
mysql = MySQL(app)




@app.route('/')
def index():
    return render_template('initial.html')

@app.route('/home',methods=['POST'])
def check():
     global username
     playuser = request.form['playuser']
     username=playuser
     cur = mysql.connection.cursor()
     cur.execute(" (select 'Easy' as level, username, min(time_elapsed) as min_time from user where level='Easy' group by username order by min_time asc limit 1) union(select 'Medium' as level, username, min(time_elapsed) as min_time from user where level='Medium' group by username order by min_time asc limit 1)union(select 'Hard' as level, username, min(time_elapsed) as min_time from user where level='Hard' group by username order by min_time asc limit 1)")
     data = cur.fetchall()
     cur.close()
     return render_template('home.html', username=username,data=data)

@app.route('/easy', methods=['GET', 'POST'])
def easy():
    return render_template('easy.html', puzzle=puzzlee)

@app.route('/medium', methods=['GET', 'POST'])
def medium():
    return render_template('medium.html', puzzle=puzzlem)

@app.route('/hard', methods=['GET', 'POST'])
def hard():
    return render_template('hard.html', puzzle=puzzleh)


@app.route("/answere", methods=['POST'])
def answere():
    ylist=[]
    for i in range(81):
        strn=str(i)
        number= request.form.get(strn)
        num = int(number)
        ylist.append(num)
    all_equal = all(x == y for x, y in zip(ylist, solutione))
    if all_equal:
        global elapsed_time 
        elapsed_time= request.form.get('elapsed_time')
        Level="Easy"
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO user(username, level, time_elapsed) VALUES (%s, %s, %s)", (username, Level,elapsed_time))
        mysql.connection.commit()
        cur.execute("(SELECT min(time_elapsed) from user where username=%s and level=%s",(username,Level))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Medium'))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username,'Hard'))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html',solution=solutione,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)
    else:
        Level="Easy"
        cur = mysql.connection.cursor()
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,Level))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Medium'))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username,'Hard'))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html',solution=solutione,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)
        

@app.route("/answerm", methods=['POST'])
def answerm():
    ylist=[]
    for i in range(81):
        strn=str(i)
        number= request.form.get(strn)
        num = int(number)
        ylist.append(num)
    all_equal = all(x == y for x, y in zip(ylist, solutionm))
    if all_equal:    
        global elapsed_time 
        elapsed_time= request.form.get('elapsed_time')
        Level="Medium"
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO user(username, level, time_elapsed) VALUES (%s, %s, %s)", (username, Level,elapsed_time))
        mysql.connection.commit()
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Easy'))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,Level))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username,'Hard'))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html' ,solution=solutionm,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)
    else:
        Level="Medium"
        cur = mysql.connection.cursor()
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Easy'))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,Level))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username,'Hard'))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html' ,solution=solutionm,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)

@app.route("/answerh", methods=['POST'])
def answerh():
    ylist=[]
    for i in range(81):
        strn=str(i)
        number= request.form.get(strn)
        num = int(number)
        ylist.append(num)
    all_equal = all(x == y for x, y in zip(ylist, solutionh))
    if all_equal:  
        global elapsed_time 
        elapsed_time= request.form.get('elapsed_time')
        Level="Hard"
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO user(username, level, time_elapsed) VALUES (%s, %s, %s)", (username, Level,elapsed_time))
        mysql.connection.commit()
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Easy'))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Medium'))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username, Level))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html' ,solution=solutionh,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)
    else:
        Level="Hard"
        cur = mysql.connection.cursor()
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Easy'))
        easy = cur.fetchone()
        easy1=easy[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level=%s",(username,'Medium'))
        medium = cur.fetchone()
        medium1=medium[0]
        cur.execute("SELECT min(time_elapsed) from user where username=%s and level= %s",(username, Level))
        hard = cur.fetchone()
        hard1=hard[0]
        cur.close()
        return render_template('answer.html' ,solution=solutionh,ylist=ylist,easy=easy1,medium=medium1,hard=hard1)

@app.route('/newgame',methods=['POST'])
def new():
     return render_template('initial.html')
        

if __name__ == '__main__':
    app.run(debug=True)