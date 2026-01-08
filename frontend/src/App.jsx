
import React, { useState } from 'react';
import Tasks from './pages/Tasks';
import Login from './pages/Login';

function App() {
  const [loggedIn, setLoggedIn] = useState(!!localStorage.getItem('access_token'));

  return (
    <div className="App">
      <h1>Task Manager</h1>
      {loggedIn ? <Tasks /> : <Login onLogin={() => setLoggedIn(true)} />}
    </div>
  );
}

export default App;
