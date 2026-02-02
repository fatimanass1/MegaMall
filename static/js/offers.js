// ======== Flash Sale Countdown Timer ========
let countdownDate = new Date();
countdownDate.setHours(countdownDate.getHours() + 24); // العدّ التنازلي لـ 24 ساعة من الآن

const hoursEl = document.getElementById("hours");
const minutesEl = document.getElementById("minutes");
const secondsEl = document.getElementById("seconds");

function updateCountdown() {
  const now = new Date().getTime();
  const distance = countdownDate - now;

  const hours = Math.floor((distance / (1000 * 60 * 60)) % 24);
  const minutes = Math.floor((distance / (1000 * 60)) % 60);
  const seconds = Math.floor((distance / 1000) % 60);

  hoursEl.innerText = hours.toString().padStart(2, "0");
  minutesEl.innerText = minutes.toString().padStart(2, "0");
  secondsEl.innerText = seconds.toString().padStart(2, "0");

  if (distance < 0) {
    clearInterval(timer);
    document.getElementById("countdown").innerText = "Expired";
  }
}

const timer = setInterval(updateCountdown, 1000);
updateCountdown();