const button = document.getElementById("openBtn");
const fortuneText = document.getElementById("fortune");

button.addEventListener("click", async function () {
  fortuneText.textContent = "Opening your cookie...";

  try {
    const response = await fetch("/api/fortune");
    const data = await response.json();
    fortuneText.textContent = data.fortune;
  } catch (error) {
    fortuneText.textContent = "The cookie crumbled. Try again!";
  }
});