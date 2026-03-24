const API_URL = "http://127.0.0.1:8000"

async function login(){
    const email = document.getElementById("email").value
    const password = document.getElementById("password").value

    const response = await fetch(`${API_URL}/user/login`,{
        method:"POST",
        headers:{
            "content-type":"application/x-www-form-urlencoded"
        },
        body:new URLSearchParams({
            username:email,
            password:password
        })
    })
    if(response.ok){
        const data = await response.json()
        localStorage.setItem("JWTToken",data.access_token)
        alert("LOGIN SUCCESSFULL")
        window.location.href="../Mainpage/home.html"
    }
    

   

    
}  

async function signup(){
    const email = document.getElementById("email").value
    const password = document.getElementById("password").value

    const response = await fetch(`${API_URL}/user/signup`,{
        method:"POST",
        headers:{
            "content-Type":"application/json"
        },
        body:JSON.stringify({
            email:email,
            password:password
        })
    })
    if(response.ok){
        const data = await response.json()
        alert("Account Created")
        window.location.href="../Mainpage/home.html"
    }
    

    
}