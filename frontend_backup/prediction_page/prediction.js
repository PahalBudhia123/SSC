const API_URL = "http://127.0.0.1:8000"

async function loadpredictions(){
    console.log("Function called")
    const token = localStorage.getItem("JWTToken")

    const response = await fetch(`${API_URL}/predict_ml`,{
        headers:{
            Authorization:"Bearer "+token
        }

  })

  const data = await response.json()

  const container = document.getElementById("predictionList")

  container.innerHTML=""

  data.forEach(item => {
    const card = document.createElement("div")
  card.className="card"
  let predicted_days
  if(item.predicted_days==0){
     predicted_days="Today"
     card.innerHTML=`
        <span>${item.item_name} </span>
        <span class= "days">${item.next_date}</span>
        <span>(${predicted_days})`

    showNotification(` You may want to restock ${item.item_name} today`)
  }
  else if(item.predicted_days==1){
     predicted_days="Tommorow"
     card.innerHTML=`
        <span>${item.item_name} </span>
        <span class= "days">${item.next_date}</span>
        <span>( ${predicted_days})`
    }
  else{
    predicted_days=item.predicted_days
    card.innerHTML=`
        <span>${item.item_name} </span>
        <span class= "days">${item.next_date}</span>
        <span>(After ${predicted_days} days))</span>`
  }

  
  
  container.appendChild(card)
  });
  

  
}

function logout(){
    localStorage.removeItem("JWTToken")
    window.location.href="../login/userHTML.html"

}

function goHome(){

}

function goItems(){

}


window.onload = loadpredictions