/* -------- CHART SETUP -------- */

let fatigueData = [];

const ctx = document.getElementById("fatigueChart");

const fatigueChart = new Chart(ctx, {

type: "line",

data: {

labels: [],

datasets: [{

label: "Fatigue Level",

data: fatigueData,

borderColor: "#00bfff",

backgroundColor: "rgba(0,191,255,0.2)",

tension: 0.4,

fill: true

}]

},

options: {

responsive: true,

scales: {

y: {

beginAtZero: true,

max: 100

}

}

}

});

/* -------- UPDATE CHART FUNCTION -------- */

function updateChart(level){

let value = 0;

if(level === "LOW") value = 20;
if(level === "MEDIUM") value = 60;
if(level === "HIGH") value = 100;

fatigueChart.data.labels.push(new Date().toLocaleTimeString());

fatigueChart.data.datasets[0].data.push(value);

if(fatigueChart.data.labels.length > 10){

fatigueChart.data.labels.shift();
fatigueChart.data.datasets[0].data.shift();

}

fatigueChart.update();

}

/* -------- DASHBOARD UPDATE -------- */

function updateDashboard(){

fetch("/status")

.then(response => response.json())

.then(data => {

document.getElementById("driver-status").innerText = data.driver_status;

document.getElementById("fatigue-level").innerText = data.fatigue_level;

document.getElementById("alert").innerText = data.alert;

let fatigueFill = document.getElementById("fatigue-fill");

let safetyScore = document.getElementById("safety-score");

let alertBox = document.getElementById("alert");

let score = 100;

if(data.fatigue_level === "LOW"){

fatigueFill.style.width = "25%";
fatigueFill.style.background = "#00ff99";
score = 100;

}

if(data.fatigue_level === "MEDIUM"){

fatigueFill.style.width = "60%";
fatigueFill.style.background = "#ffaa00";
score = 70;

}

if(data.fatigue_level === "HIGH"){

fatigueFill.style.width = "100%";
fatigueFill.style.background = "#ff4444";
score = 40;

}

safetyScore.innerText = score + "%";

if(data.alert === "Fatigue Detected!"){

alertBox.classList.add("alert-danger");

}
else{

alertBox.classList.remove("alert-danger");

}

/* Update fatigue chart */

updateChart(data.fatigue_level);

});

}

/* -------- AUTO REFRESH -------- */

setInterval(updateDashboard, 2000);

/* -------- LIVE CLOCK -------- */

function updateTime(){

let now = new Date();

document.getElementById("time").innerText =
now.toLocaleTimeString();

}

setInterval(updateTime, 1000);
