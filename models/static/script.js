const algorithm = document.getElementById("algorithm");
const result = document.getElementById("result");

function getFlowerData() {
  return {
    sepal_length: Number(document.getElementById("sepal_length").value),
    sepal_width: Number(document.getElementById("sepal_width").value),
    petal_length: Number(document.getElementById("petal_length").value),
    petal_width: Number(document.getElementById("petal_width").value)
  };
}

document.getElementById("runModel").addEventListener("click", async () => {
  const selected = algorithm.value;
  const endpoint = selected === "kmeans" ? "/api/cluster" : `/api/predict/${selected}`;
  result.textContent = "Working...";

  try {
    const response = await fetch(endpoint, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(getFlowerData())
    });
    const data = await response.json();
    if (!response.ok || data.error) throw new Error(data.error || "Request failed");

    if (selected === "kmeans") {
      result.textContent = `K-Means placed this flower in cluster ${data.cluster}.`;
    } else {
      result.textContent = `Prediction: ${data.prediction.toUpperCase()} (class ${data.prediction_number})`;
    }
  } catch (error) {
    result.textContent = "Error: " + error.message;
  }
});

// Reinforcement Learning game
let currentState = 0;
let finished = false;

function drawGrid() {
  const grid = document.getElementById("grid");
  grid.innerHTML = "";
  for (let i = 0; i < 16; i++) {
    const cell = document.createElement("div");
    cell.className = "cell";
    if (i === currentState) {
      cell.classList.add("agent");
      cell.textContent = "🤖";
    } else if (i === 15) {
      cell.classList.add("goal");
      cell.textContent = "🏁";
    } else {
      cell.textContent = i;
    }
    grid.appendChild(cell);
  }
}

document.getElementById("nextMove").addEventListener("click", async () => {
  if (finished) return;
  try {
    const response = await fetch("/api/rl/step", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({state: currentState})
    });
    const data = await response.json();
    currentState = data.new_state;
    drawGrid();
    const status = document.getElementById("gameStatus");
    status.textContent = `Agent moved ${data.action_name}. Reward: ${data.reward}. Current cell: ${currentState}.`;
    if (data.reached_goal) {
      status.textContent += " The agent reached the goal!";
      finished = true;
    }
  } catch (error) {
    document.getElementById("gameStatus").textContent = "Game error: " + error.message;
  }
});

document.getElementById("resetGame").addEventListener("click", () => {
  currentState = 0;
  finished = false;
  document.getElementById("gameStatus").textContent = "Start position: 0";
  drawGrid();
});

drawGrid();
