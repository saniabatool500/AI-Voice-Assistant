const sendBtn = document.getElementById("send-btn");
const micBtn = document.getElementById("mic-btn");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");

let currentAudio = null;
let isListening = false;

// =======================
// Add Message
// =======================

function addMessage(text, sender){

    const div = document.createElement("div");

    div.className = sender + "-message";

    div.innerText = text;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;

}

// =======================
// Send Message
// =======================

async function sendMessage(){

    const message = userInput.value.trim();

    if(message==="") return;

    addMessage(message,"user");

    userInput.value="";

    sendBtn.disabled=true;
    micBtn.disabled=true;

    try{

        if(currentAudio){

            currentAudio.pause();

            currentAudio.currentTime=0;

        }

        const response = await fetch("/chat",{

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify({

                message:message

            })

        });

        const data = await response.json();

        addMessage(data.reply,"bot");

        if(data.audio){

            currentAudio = new Audio(data.audio);

            currentAudio.play();

            currentAudio.onended=function(){

                sendBtn.disabled=false;
                micBtn.disabled=false;

            };

        }
        else{

            sendBtn.disabled=false;
            micBtn.disabled=false;

        }

    }

    catch(error){

        console.log(error);

        addMessage("Server Error","bot");

        sendBtn.disabled=false;
        micBtn.disabled=false;

    }

}

// =======================
// Buttons
// =======================

sendBtn.onclick = sendMessage;

userInput.addEventListener("keypress",function(e){

    if(e.key==="Enter"){

        sendMessage();

    }

});

// =======================
// Speech Recognition
// =======================

const SpeechRecognition =
window.SpeechRecognition ||
window.webkitSpeechRecognition;

if(SpeechRecognition){

    const recognition = new SpeechRecognition();

    recognition.lang="en-US";

    recognition.interimResults=false;

    recognition.continuous=false;

    recognition.maxAlternatives=1;

    micBtn.onclick=function(){

        if(isListening) return;

        isListening=true;

        micBtn.innerHTML="🎙️";

        recognition.start();

    };

    recognition.onresult=function(event){

        userInput.value=event.results[0][0].transcript;

        isListening=false;

        micBtn.innerHTML="🎤";

        sendMessage();

    };

    recognition.onerror=function(){

        isListening=false;

        micBtn.innerHTML="🎤";

    };

    recognition.onend=function(){

        isListening=false;

        micBtn.innerHTML="🎤";

    };

}
else{

    alert("Speech Recognition is not supported in this browser.");

}