import { useState, useEffect } from 'react'
import './App.css'

// Описываем тип данных для курсов
interface Rates {
  [key: string]: number;
}

function App() {
  const [rates, setRates] = useState<Rates>({});
  const [wsStatus, setWsStatus] = useState('Disconnected');

  // 1. Загрузка начальных данных через REST
  useEffect(() => {
    fetch('http://localhost:8000/api/rates')
      .then(res => res.json())
      .then(data => setRates(data))
      .catch(err => console.error("REST Error:", err));
  }, []);

  // 2. Подключение к WebSocket
  useEffect(() => {
    const ws = new WebSocket('ws://127.0.0.1:8000/ws');

    ws.onopen = () => setWsStatus('Connected 🟢');
    ws.onclose = () => setWsStatus('Disconnected 🔴');
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      // Обновляем только изменившийся курс
      setRates(prev => ({ ...prev, [data.pair]: data.new_rate }));
    };

    return () => ws.close();
  }, []);

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif', textAlign: 'center' }}>
      <h1>Currency Portfolio Project</h1>
      <p>WebSocket Status: {wsStatus}</p>
      
      <div style={{ display: 'flex', justifyContent: 'center', gap: '20px', marginTop: '20px' }}>
        {Object.entries(rates).map(([pair, rate]) => (
          <div key={pair} style={{ border: '1px solid #ccc', padding: '20px', borderRadius: '8px', minWidth: '150px' }}>
            <h3>{pair}</h3>
            <p style={{ fontSize: '24px', fontWeight: 'bold', color: '#2c3e50' }}>{rate}</p>
          </div>
        ))}
      </div>
    </div>
  )
}

export default App