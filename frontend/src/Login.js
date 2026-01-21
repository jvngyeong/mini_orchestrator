// frontend/src/Login.js
import { useState } from "react";

function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = () => {
    alert(username+ password)
  };

  return (
    <div>
      <h1>Login</h1>
      <input value={username} onChange={e => setUsername(e.target.value)} placeholder="아이디"/>
      <input value={password} onChange={e => setPassword(e.target.value)} type="password" placeholder="비밀번호"/>
      <button onClick={handleLogin}>로그인</button>
    </div>
  );
}

export default Login;