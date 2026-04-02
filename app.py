#connecting python to MySQL

import mysql.connector
from flask import Flask, render_template, request, redirect

db=mysql.connector.connect(
    host="localhost",   #XAMPP server
    user="root",        #default user
    password="",        #default XAMPP password
    database="notes_app"#the database I created for this app
)


#creates the flask app object that rus everything
app=Flask(__name__)

#Home route
#The homepage(route is like a url address and / means the home page)
@app.route("/")

#function to run when someone visits
def home():
    cursor=db.cursor()
    cursor.execute("SELECT *FROM notes")#fetches all notes
    notes=cursor.fetchall()
    cursor.close()
    return render_template("index.html", notes=notes)

#Route to add a note (users to add data)
@app.route("/add", methods=["POST"])#/add new url where data goes  form sends POST request(data sending)

def add_note():
    note_content=request.form["content"]
    #use a fresh cursor for each action
    cursor=db.cursor()

    cursor.execute("INSERT INTO notes (content) VALUES (%s)",(note_content,))

    db.commit()#aves changes 
    cursor.close()

    return redirect("/")#goes back to home page

@app.route("/delete/<int:note_id>")
def delete_note(note_id):
    cursor=db.cursor()
    #SQl command to remove the specific row using its ID
    cursor.execute("DELETE FROM notes WHERE id =%s",(note_id,))
    db.commit()
    cursor.close()
    #Go back to the homepage to see the update list
    return redirect("/")

@app.route("/edit/<int:note_id>",methods=["GET","POST"])
def edit_note(note_id):
    cursor=db.cursor()
    if request.method=="POST":
        new_content=request.form.get("content")
        cursor.execute("UPDATE notes SET content=%s WHERE id=%s",(new_content,note_id))
        db.commit()
        cursor.close()
        return redirect("/")
    #GET request:Load te existing note to show in the edit box
    cursor.execute("SELECT *FROM notes WHERE id=%s",(note_id,))
    note=cursor.fetchone()
    cursor.close()
    return render_template("edit.html",note=note) 

#start server
if __name__=="__main__":
    app.run(debug=True,port=5500)#debug=True auto-reload the server if the code changes
