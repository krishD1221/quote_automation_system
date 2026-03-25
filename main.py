from flask import Flask,jsonify,request
from database import get_all_quotes,get_q_by_author,search_quotes
import threading
import time
from scraper1 import scrape_quot




app=Flask(__name__)

@app.route("/quos")
def quos():
    
    data=get_all_quotes()
    return jsonify(data)



@app.route("/auth")
def auth():
    
    authors=request.args.get("authors")
    if authors: 
        return jsonify(get_q_by_author(authors))
    
    return jsonify(get_all_quotes()) 



@app.route("/search")
def search():
    
    keyword=request.args.get("keyword")
    return jsonify(search_quotes(keyword))


def run_scheduler():
    while True:
        print("Running scraper in background....")
        scrape_quot()
        time.sleep(300)


if __name__=="__main__":
    

    thread=threading.Thread(target=run_scheduler,daemon=True)
    thread.start()
    app.run(debug=True) 
