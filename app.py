# Flask 기능 + pymysql 가져오기
from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# MySQL 연결 함수
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="1234",
        db="board_db",
        charset="utf8"
    )

# "/" 주소로 들어오면 실행
@app.route("/")
def home():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts")   # 모든 글 조회
    posts = cursor.fetchall()
    conn.close()
    return render_template("board.html", posts=posts)

# "/write" 주소로 POST 요청이 오면 실행
@app.route("/write", methods=["POST"])
def write():
    title = request.form["title"]
    content = request.form["content"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO posts (title, content) VALUES (%s, %s)", (title, content))
    conn.commit()   # 저장 확정
    conn.close()

    return redirect("/")

app.run(debug=True)