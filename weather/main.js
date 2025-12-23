async function getWeather(city) {
  const response = await fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=01c41033489cd806182c7ca37f58b806`);
  const data = await response.json();
  const { coord, weather, main, wind, sys, name } = data
  console.log(data)
}
getWeather("Kyiv");