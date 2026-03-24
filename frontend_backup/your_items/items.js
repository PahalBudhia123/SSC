 function searchItem(){
    console.log("Function serach called")
    const input = document.getElementsByClassName("searchbar")[0].value.toLowerCase()
    if(!input || input.value=="undefined"){
        console.log("Value is not there")
    }
    const items = document.querySelectorAll('#Shopping-List li')

    items.forEach(item => {
        const text = item.innerText.toLowerCase()
        
        if(text.includes(input)){
            item.style.display="list-item"
        }
        else{
            item.style.display="none"
        }

    });
}

 async function showHistory(){
    const API_URL = "http://127.0.0.1:8000"
    console.log("Function called")
    const token = localStorage.getItem("JWTToken")
    console.log(token)
    const response = await fetch(`${API_URL}/shopping/history`,{
        headers:{
            "Authorization": "Bearer "+token
        }
    })
    const data = await response.json()

    const grouped ={}

    data.forEach(item =>{
        const date = item.purchase_date
        if(!grouped[date]){
            grouped[date]=[]
            }
        grouped[date].push(item)

    })

    const list = document.getElementById("Shopping-List")
    list.innerHTML=""
   
    for(const date in grouped){
         const card = document.createElement("div")
        card.classList.add("card")
        const title = document.createElement("h3")
        title.innerText=date
        card.appendChild(title)

        grouped[date].forEach(item =>{
            const li = document.createElement("li")
            li.innerText= `${item.name}(Qty: ${item.quantity})`
            card.appendChild(li)
            
        })
        list.appendChild(card)

    }
}
window.onload= showHistory