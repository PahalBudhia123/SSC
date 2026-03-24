const API_URL = "http://127.0.0.1:8000"

async function addItem(){
    const name = document.getElementById("itemName").value
    const quantity = parseInt(document.getElementById("quantity").value)

    const token = localStorage.getItem("JWTToken")

    const response = await fetch(`${API_URL}/shopping/items`,{
        method :"POST",
        headers:{
            "Content-Type":"application/json",
            Authorization:"Bearer "+token
        },
        body:JSON.stringify({
            name:name,
            quantity:quantity,
            notes:""
        })
    })
    const data = await response.json()
    console.log(data)
    if(response.ok){
        document.getElementById("itemName").value=""
        document.getElementById("quantity").value=""
        loadItems()
    }
}

async function loadItems(){
    const token = localStorage.getItem("JWTToken")

    const response = await fetch(`${API_URL}/shopping/today`,{
        headers:{
            Authorization:"Bearer "+token
        }
    })

    const data = await response.json()
    console.log(data)
    const list = document.getElementById("Shopping-List")
    list.innerHTML=""

    data.forEach(item=>{
        const li = document.createElement("li")
        li.innerText=item.name + "(Qty: "+item.quantity+")"

        list.appendChild(li)
        console.log(li)
    })
}
function logout(){
        localStorage.removeItem("JWTToken")
        window.location.href = "../login/userHTML.html"
    }
async function loadpredictions(){
    console.log("Function called")
    const token = localStorage.getItem("JWTToken")

    const response = await fetch(`${API_URL}/predict_ml`,{
        headers:{
            Authorization:"Bearer "+token
        }

  })

  const data = await response.json()
  data.forEach(item => {
  let predicted_days
  if(item.predicted_days==0){
     predicted_days="Today"
    showNotification(` You may want to restock ${item.item_name} today`)
  }
  else if(item.predicted_days==1){
     predicted_days="Tommorow"
     showNotification(`You may need to buy ${item.item_name} tommorow`)
  }
})
}

function showNotification(message){
    const notif = document.createElement("div")
    notif.className="notification"
    notif.innerHTML=`<b>${message}</b>`

    document.body.appendChild(notif)
}
window.onload = function(){
    loadpredictions();loadItems();
}