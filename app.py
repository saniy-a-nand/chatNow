from flask import Flask , render_template , request , session , redirect, url_for, flash
from flask_socketio import SocketIO , emit , join_room , leave_room
import logging
import os

# Suppress Werkzeug request logs
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

# Optional: suppress Flask-SocketIO logs too
os.environ['FLASK_ENV'] = 'production'  # disables debug logs



# App Intialisation
app = Flask(__name__)
app.secret_key = 'your-very-secret-key' 

app.config['SECRET-KEY'] = 'This-is-a-secret-key' #security : Flask uses signed cookies
# SECRET_KEY is used to cryptographically sign that data.

# Intialize Flask-SockeIO
socketio = SocketIO(app, cors_allowed_origins="*", logger=False, engineio_logger=False)



# Routes :  this a decorator function
@app.route('/',methods=['GET','POST'])  
def index() :
    if request.method == 'POST' :
        #accept user nickname
        nickname = request.form.get('nickname')

        room = request.form.get('room')

        if not nickname :
            flash("Please enter nickname to join the chat",'danger')

            return render_template('index.html')
        #Store the nickname in session variable
        session['nickname'] = nickname
        session['room'] = room

        return render_template('chat.html',nickname = nickname, room = room)

    #If get meathod
    return render_template('index.html') 
@app.route('/chat',methods = ['GET','POST'])
def chat():
    if 'nickname' not in session or 'room' not in session :
        flash('Please enter a nickname and room to access the chat.','danger')
        return redirect(url_for('index'))
    return render_template('chat.html',nickname = session['nickname'],room = session['room'])


# socket IO event Handlers
@socketio.on('join')
def on_join(data) :
    nickname = data['nickname']
    room = data['room']

    join_room(room)
    emit('status',{'msg' : f'{nickname} has entered the room. Say Hello!' , 'type' :'info'} , to=room)

    # Log it on the server side for debugging
    print(f'{nickname} has joined the : {room}')



@socketio.on('leave')
def on_leave(data) :
    nickname = data['nickname']
    room = data['room']

    leave_room(room)
    emit('status' , {'msg' : f'{nickname} has left the room. Bye Bye!','type' : 'warning'}, to = room)

    # Log it on the server side for debugging
    print(f'{nickname} has left the room : {room}')


@socketio.on('message') 
def on_message(data) :
    nickname = data['nickname']
    message = data['message']
    room = data['room']
    timestamp = data['timestamp']


    print(f'[{timestamp}] {nickname} in {room} : {message}') #Server side logging

    emit('chat_message' , {'nickname' : nickname , 'message' : message , 'timestamp' : timestamp}, to = room)


@app.errorhandler(404)
def page_not_found(e) :
    flash("Ooops!  That page does not exist. Let's get you back to the chat.", "danger")
    return redirect(url_for('index'))




# Run the App
if __name__ == '__main__':
    socketio.run(app,debug=True) #ensures sockeio server is properly started along with flask 

#debug : True don't use in production environment.
# debug=True it auto loads the server and code change and gives us the debugger.
# In Flask, session is a special dictionary-like object used to store
# data across multiple requests from the same user.

