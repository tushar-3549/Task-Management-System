
import { useEffect, useState } from 'react';
import api from '../services/api';

export default function Tasks() {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    api.get('tasks/')
      .then(res => setTasks(res.data))
      .catch(err => console.log(err));
  }, []);

  return (
    <ul>
      {tasks.map(t => <li key={t.id}>{t.title}</li>)}
    </ul>
  );
}
