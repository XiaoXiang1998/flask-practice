from flask import Flask #逼我綁信用卡所以用不起來 Heroku腦殘
app=Flask(__name__) #代表目前執行的模組


@app.route("/") #函式的裝飾(Decorator):以函式為基礎，提供附加的功能
def home():
    return "Hello Flask2"

@app.route("/test") #代表我們要處理網站的路徑
def test():
    return "This is Test"

if __name__=="__main__": #如果以主程式執行
    app.run() #立即啟動伺服器