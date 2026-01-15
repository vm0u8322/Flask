# 匯入 Flask 類別
from flask import Flask
from flask import render_template

#建立Flask類別的實體(instance)
app = Flask(__name__)

# 配對網址和執行的函數
@app.route("/page/<name>") #route fast API : GET 網址後面要打/page/@@@(隨便的字)才有畫面 原網址沒有 因為是導到那個畫面
def home(name):
    return render_template("index.html",name=name)

if __name__ == "__main__":
    app.run(debug=True)