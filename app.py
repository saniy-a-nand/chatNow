from flask import Flask , render_template , request , session , redirect, url_for, flash
from flask_socketio import SocketIO , emit , join_room , leave_room
from logger import logger
from dotenv import load_dotenv
import os


# load env variables
load_dotenv()

# Intialise server
app = Flask(__name__)


# Set secret key 
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') 

# Intialise Socket IO
socketio = SocketIO(app, cors_allowed_origins="*", logger=True, engineio_logger=False)

# Home Page (nickname + session)
@app.route('/',methods=['GET','POST'])  
def index() :
    if request.method == 'POST' :
        nickname = request.form.get('nickname','').strip()
        room = request.form.get('room','').strip()

        if not nickname :
            flash("Please enter nickname to join the chat",'danger')
            return render_template('home.html')
        
        if  not room :
            room = 'General'

        #Store validated nickname and room 
        session['nickname'] = nickname
        session['room'] = room
        return render_template('chat.html',nickname = nickname, room = room)
    
    # GET
    return render_template('home.html') 


# Chat Page Route
@app.route('/chat',methods = ['GET','POST'])
def chat():
    if 'nickname' not in session or 'room' not in session :
        flash('Please enter a nickname and room to access the chat.','danger')
        return redirect(url_for('index'))
    return render_template('chat.html',nickname = session['nickname'],room = session['room'])


# socket IO event Handlers
@socketio.on('join')
def on_join(data) :
    nickname = data.get('nickname')
    room = data.get('room')

    if not nickname or not room :
        return
    join_room(room)
    emit('status',{'msg' : f'{nickname} has entered the room. Say Hello!' , 'type' :'info'} , room=room)
    logger.info(f'{nickname} has joined the : {room}')


@socketio.on('leave')
def on_leave(data) :
    nickname = data.get('nickname')
    room = data.get('room')

    if not nickname or not room :
        return

    leave_room(room)
    emit('status' , {'msg' : f'{nickname} has left the room. Bye Bye!','type' : 'warning'}, room = room)
    logger.info(f'{nickname} has left the room : {room}')


@socketio.on('message') 
def on_message(data) :
    nickname = data.get('nickname')
    message = data.get('message')
    room = data.get('room')
    timestamp = data.get('timestamp')

    if not all([nickname , message , room , timestamp]) :
        return

    logger.info(f'[{timestamp}] {nickname} in {room} : {message}') 
    emit('chat_message' , {'nickname' : nickname , 'message' : message , 'timestamp' : timestamp}, room = room)


@app.errorhandler(404)
def page_not_found(e) :
    flash("Ooops!  That page does not exist. Let's get you back to the chat.", "danger")
    return redirect(url_for('index')) , 404

# Start the App
if __name__ == '__main__':
    socketio.run(app,debug=True)
