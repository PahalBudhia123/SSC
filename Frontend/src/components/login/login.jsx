import './login.css'
import { useState } from 'react'
import illustration from '../../assets/image1.jpg'
import {Link} from "react-router-dom"
function Login(){
    const[message,setMessage]=useState("");
        const handleSubmit = async (e)=>{
            e.preventDefault();
            const form = e.target;
            const email = form.email.value;
            const password = form.password.value
    
            const data = {email,password};
    
            try{
                const response = await fetch("http://127.0.0.1:8000/user/signup",{
                    method : "POST",
                    headers:{
                        "Content-Type":"application/json",
                    },
                    body:JSON.stringify(data),
                })
    
                const result = await response.json();
                console.log('Server response: ',result);
                if(response.ok){
                    setMessage("Login successfull !...")
                
                setTimeout(()=>{
                    window.location.href="/main";
                 
                },2000);
            }
            else{
                setMessage(result.message || "Signup Failed");
                }
            }
                catch(error){
                    setMessage("An error occurred. Please try again.");
                    console.error(error);
                }
              
            }
    
   


return(
    <div className="login-container">
      <div className="login-card">
        <h1 className="logo">🛒 ShopGenie</h1>
        <h2>Welcome Back!</h2>

    
        <form className="login-form" onSubmit={handleSubmit}>
          <label>Email: </label>
          <input type="email" placeholder="you@gmail.com" required name="email" />

          <label>Password:</label>
          <input type="password" placeholder="••••••••" required name="password" />

          <div className="form-footer">
            <a href="#" className="forgot-password">Forgot Password?</a>
          </div>

          <button type="submit" className="btn-submit">Log In</button>

          <div className="signup-text">
            Don't have an account? <Link to="/signup">Sign up</Link>
          </div>
        </form>
      </div>

      <div className="illustration">
        <img src={illustration} alt="illustration" />
      </div>
      {message && <p className="status-message">{message}</p>}
 
    </div>
  )
}

export default Login
