const number1 = document.getElementById("number1");
const number2 = document.getElementById("number2");
const number3 = document.getElementById("number3");
const attemptsEl = document.getElementById("attempts");
const resultsEl = document.getElementById("results");
const resultImg = document.getElementById("game-result-img");
const submitBtn = document.querySelector(".submit-button");

let attempts = 9;
let answer = [];

while (answer.length < 3) {
  const num = Math.floor(Math.random() * 10);

  if (!answer.includes(num)) {
    answer.push(num);
  }
}
attemptsEl.textContent = attempts;

number1.value = "";
number2.value = "";
number3.value = "";

resultsEl.innerHTML = "";
resultImg.src = "";

function check_numbers() {
  if (number1.value === "" || number2.value === "" || number3.value === "" ) {
    number1.value = "";
    number2.value = "";
    number3.value = "";
    return;
  }
  const guess = [
    Number(number1.value),
    Number(number2.value),
    Number(number3.value)
  ];

  let strike = 0;
  let ball = 0;

  for (let i = 0; i < 3; i++) {
    if (guess[i] === answer[i]) {
      strike += 1;
    } else if (answer.includes(guess[i])) {
      ball += 1;
    }
  }

  let resultHTML = "";
  if (strike === 0 && ball === 0) {
    resultHTML = `<span class="num-result out">O</span>`;
  } else {
    resultHTML = strike + ` <span class="num-result strike">S</span> `
               + ball + ` <span class="num-result ball">B</span>`;
  }

  resultsEl.innerHTML +=
    `<div class="check-result">
       <div class="left">` + guess[0] + ` ` + guess[1] + ` ` + guess[2] + `</div>
       <div class="right">` + resultHTML + `</div>
     </div>`;

  attempts -= 1;
  attemptsEl.textContent = attempts;

  number1.value = "";
  number2.value = "";
  number3.value = "";

  if (strike === 3) {
    resultImg.src = "./success.png";
    submitBtn.disabled = true;
  } else if (attempts === 0) {
    resultImg.src = "./fail.png";
    submitBtn.disabled = true;
  }

}
