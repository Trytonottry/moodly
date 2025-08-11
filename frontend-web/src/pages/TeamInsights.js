import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';

const TeamInsights = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    const fetchInsights = async () => {
      const token = localStorage.getItem('token');
      const res = await axios.get('http://localhost:8000/api/hr/team-insights', {
        headers: { Authorization: `Bearer ${token}` }
      });
      // Пример данных:
      setData([
        { date: 'Пн', mood: 6.2 },
        { date: 'Вт', mood: 5.8 },
        { date: 'Ср', mood: 4.1 },
        { date: 'Чт', mood: 6.0 },
        { date: 'Пт', mood: 7.3 },
      ]);
    };
    fetchInsights();
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>Среднее настроение команды</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <XAxis dataKey="date" />
          <YAxis domain={[0, 10]} />
          <Tooltip />
          <Bar dataKey="mood" fill="#4f46e5" />
        </BarChart>
      </ResponsiveContainer>

      <div style={{ marginTop: 30 }}>
        <h3>⚠️ Сотрудники с признаками выгорания</h3>
        <ul>
          <li>Анна — 3 дня подряд низкое настроение</li>
          <li>Дмитрий — мало сна + высокая активность</li>
        </ul>
      </div>
    </div>
  );
};

export default TeamInsights;