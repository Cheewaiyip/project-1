function convertUnit() {
  const value = Number(document.getElementById("value").value);
  const conversion = document.getElementById("conversion").value;
  const result = document.getElementById("result");

  if (Number.isNaN(value)) {
    result.textContent = "Please enter a number.";
    return;
  }

  if (conversion === "kmToMi") {
    result.textContent = `${value.toFixed(2)} km = ${(value * 0.621371).toFixed(2)} miles`;
  } else {
    result.textContent = `${value.toFixed(2)} miles = ${(value / 0.621371).toFixed(2)} km`;
  }
}

document.getElementById("value").addEventListener("keypress", function (event) {
  if (event.key === "Enter") {
    convertUnit();
  }
});
