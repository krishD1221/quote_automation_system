import sqlite3

def init_db():
    conn=sqlite3.connect("scrab.db")
    cursor=conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS quotes(id INTEGER PRIMARY KEY,text TEXT UNIQUE,author TEXT)")
    conn.commit()
    conn.close()

def insert_quote(text,author):
    conn=sqlite3.connect("scrab.db")
    cursor=conn.cursor()
    try:
        cursor.execute("""INSERT INTO quotes(text,author) VALUES(?,?)""",(text,author))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    conn.close()

def get_all_quotes():
    import sqlite3

    conn=sqlite3.connect("scrab.db")
    cursor=conn.cursor()
    cursor.execute("SELECT*FROM quotes")
    rows=cursor.fetchall()
    conn.close()
  
    return rows

def get_q_by_author(author):
    import sqlite3

    conn=sqlite3.connect("scrab.db")
    cursor=conn.cursor()
    cursor.execute("""SELECT*FROM quotes WHERE author=?""",(author,))
    rows=cursor.fetchall()
    conn.close()
    return rows
    

def search_quotes(keyword):
    import sqlite3
    conn=sqlite3.connect("scrab.db")
    cursor=conn.cursor()
    cursor.execute("""SELECT*FROM quotes WHERE text LIKE ?""",('%'+keyword+'%',))
    rows=cursor.fetchall()
    
    conn.close()
    
    return rows



init_db()
#search_quotes("still")
#get_q_by_author("Albert Einstien")

