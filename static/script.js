let seconds = 0;
let timer = null;

const timerText = document.getElementById("timer");
const statusText = document.getElementById("status");

const startBtn = document.getElementById("startBtn");
const endBtn = document.getElementById("endBtn");
const newBtn = document.getElementById("newBtn");

function startTimer() {

    seconds = 0;

    clearInterval(timer);

    timer = setInterval(function () {

        seconds++;

        let min = String(Math.floor(seconds / 60)).padStart(2, "0");
        let sec = String(seconds % 60).padStart(2, "0");

        timerText.innerHTML = min + ":" + sec;

    }, 1000);

}

function stopTimer() {

    clearInterval(timer);

}


startBtn.onclick = function () {

    statusText.innerHTML = "🎤 Listening...";

    startTimer();

    fetch("/start", {
        method: "POST"
    })

    .then(response => response.json())

    .then(data => {

        document.getElementById("userText").innerHTML = data.user;

        document.getElementById("aiText").innerHTML = data.assistant;

        statusText.innerHTML = "🤖 Speaking...";

        stopTimer();

    })

    .catch(function () {

        statusText.innerHTML = "❌ Error";

        stopTimer();

    });

};


endBtn.onclick = function () {

    stopTimer();

    statusText.innerHTML = "📴 Call Ended";

};


newBtn.onclick = function () {

    document.getElementById("userText").innerHTML = "Speak something...";

    document.getElementById("aiText").innerHTML = "Waiting for your voice...";

    statusText.innerHTML = "Waiting...";

    timerText.innerHTML = "00:00";

};