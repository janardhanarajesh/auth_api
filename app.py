from flask import Flask,request,jsonify,session
from flask_cors import CORS
import sqlite3
app=Flask(__name__)
CORS(app)
app.secret_key="secret"
path="/var/data/database.db"
def init_db():
    conn=sqlite3.connect(path)
    cursor=conn.cursor()
    cursor.execute("""
    CREATE TABLE user IF NOT EXISTS(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               username TEXT,
               password TEXT
               )
    """)
    conn.commit()
    conn.close()
init_db()
def con_db():
    conn=sqlite3.connect(path)
    conn.row_factory=sqlite3.Row
    return conn
@app.route("/")
def home():
    return "working properly"
@app.route("/register", methods=["POST"])
def register():
    data=request.json
    username=data["username"]
    password=data["password"]
    conn=con_db()
    cur=conn.cursor()
    data=cur.execute("SELECT * FROM user WHERE username=?",(username,)).fetchall()
    if data:
        return jsonify({
            "status":"user already found"
        })
    else:
        cur.execute("INSERT INTO user (username,password) VALUES (?,?)",(username,password))
        conn.commit()
        conn.close()
        return jsonify({
            "status":"user inserted",
                       })
@app.route("/login",methods=["POST"])
def login():
    data=request.json
    username=data["username"]
    password=data["password"]
    conn=con_db()
    cursor=conn.cursor()
    data=cursor.execute("SELECT * FROM user WHERE username=? AND password=?",(username,password)).fetchall()
    if data:
        session["username"]=username
        return jsonify({
            "status":"login successful",
            "username":session.get("username")
        })
    else:
        return jsonify({
            "status":"invalid name or password"
        })
if __name__=="__main__":
    app.run()