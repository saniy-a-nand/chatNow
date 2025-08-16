if (document.getElementById('chat-message')) {
    const socket = io();

    const messageForm = document.getElementById('message-form');
    const messageInput = document.getElementById('message-input');
    const chatMessages = document.getElementById('chat-message');
    const nicknameDisplay = document.getElementById('nickname-display');
    const roomDisplay = document.getElementById('room-display');

    const nickname = nicknameDisplay ? nicknameDisplay.textContent : 'Anonymous';
    const room = roomDisplay ? roomDisplay.textContent : 'General';

    messageForm.addEventListener('submit', function (e) {
        e.preventDefault();
        console.log('Message form submitted!!')
        const message = messageInput.value.trim();

        if (message) {
            const now = new Date();
            const timestamp = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

            socket.emit('message', {
                nickname,
                message,
                room,
                timestamp
            });
            messageInput.value = '';
        }
    });

    socket.on('connect', function () {
        socket.emit('join', { nickname, room });
        console.log('Connected to Socket.IO!');
    });

    socket.on('status', function (data) {
        const statusElement = document.createElement('div');
        statusElement.classList.add('chat-message', data.type);
        statusElement.innerHTML = `<em>${data.msg}</em>`;
        chatMessages.appendChild(statusElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    });

    socket.on('chat_message', function (data) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('chat-message');

        if (data.nickname == nickname) {
            messageElement.classList.add("my-message");
        } else {
            messageElement.classList.add("other-message");
        }

        messageElement.innerHTML = `
            <span class="message-timestamp">${data.timestamp}</span>
            <span class="message-nickname">${data.nickname}</span>
            <span class="message-text">${data.message}</span>
        `;
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    });

    window.addEventListener('beforeunload', function () {
        socket.emit('leave', { nickname, room });
    });
}
