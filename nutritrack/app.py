import os, sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, render_template, request, redirect, abort
app=Flask(__name__)
DB=os.environ.get('DB_PATH','data/food.db')
FOODS={'Idli':(146,4.5,1.5,28,1),'Dosa':(168,4,1.5,28,5),'Cooked rice':(130,2.7,0.4,28,0.3),'Chapati':(297,9,7,46,8),'Cooked dal':(116,9,8,20,0.4),'Boiled egg':(155,13,0,1.1,11),'Cooked chicken breast':(165,31,0,0,3.6),'Banana':(89,1.1,2.6,23,0.3),'Apple':(52,0.3,2.4,14,0.2),'Milk':(61,3.2,0,4.8,3.3),'Paneer':(265,18,0,3,20),'Cooked oats':(71,2.5,1.7,12,1.5),'Curd':(61,3.5,0,4.7,3.3),'Cooked chickpeas':(164,8.9,7.6,27,2.6)}
MEALS=['Breakfast','Lunch','Dinner','Snack']
def today(): return datetime.now(ZoneInfo(os.environ.get('TZ','Asia/Kolkata'))).date().isoformat()
def connect():
    os.makedirs(os.path.dirname(DB) or '.',exist_ok=True)
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row
    db.execute('CREATE TABLE IF NOT EXISTS meals (id INTEGER PRIMARY KEY, day TEXT, meal TEXT, food TEXT, grams REAL, calories REAL, protein REAL, fiber REAL, carbs REAL, fat REAL)'); return db
@app.get('/')
def index():
    day=request.args.get('day',today())
    try: datetime.strptime(day,'%Y-%m-%d')
    except ValueError: abort(400)
    with connect() as db: rows=db.execute('SELECT * FROM meals WHERE day=? ORDER BY id DESC',(day,)).fetchall()
    totals=[sum(r[k] for r in rows) for k in ['calories','protein','fiber','carbs','fat']]
    return render_template('index.html',rows=rows,totals=totals,foods=FOODS,meals=MEALS,day=day,today=today())
@app.post('/add')
def add():
    food=request.form.get('food'); meal=request.form.get('meal'); day=request.form.get('day',today())
    try:
        grams=float(request.form['grams']); datetime.strptime(day,'%Y-%m-%d')
        assert 0<grams<=5000 and food in FOODS and meal in MEALS
    except (ValueError,KeyError,AssertionError): abort(400)
    with connect() as db: db.execute('INSERT INTO meals(day,meal,food,grams,calories,protein,fiber,carbs,fat) VALUES(?,?,?,?,?,?,?,?,?)',(day,meal,food,grams,*[v*grams/100 for v in FOODS[food]]))
    return redirect('/?day='+day)
@app.post('/delete/<int:id>')
def delete(id):
    with connect() as db: db.execute('DELETE FROM meals WHERE id=?',(id,))
    return redirect('/')
