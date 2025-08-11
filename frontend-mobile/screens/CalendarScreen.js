import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, Alert } from 'react-native';
import { Calendar } from 'react-native-calendars';
import axios from 'axios';

export default function CalendarScreen() {
  const [markedDates, setMarkedDates] = useState({});

  useEffect(() => {
    fetchMoodData();
  }, []);

  const fetchMoodData = async () => {
    try {
      const token = "ваш-jwt-токен"; // из AsyncStorage
      const response = await axios.get('http://your-ip:8000/api/mood/', {
        headers: { Authorization: `Bearer ${token}` }
      });

      const dates = {};
      response.data.forEach(entry => {
        const date = entry.created_at.split('T')[0]; // '2025-04-05'
        const color = entry.mood_score >= 7 ? '#10B981' : entry.mood_score >= 4 ? '#F59E0B' : '#EF4444';
        dates[date] = { marked: true, dotColor: color };
      });

      setMarkedDates(dates);
    } catch (err) {
      Alert.alert("Ошибка", "Не удалось загрузить данные");
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Ваше настроение</Text>
      <Calendar
        markedDates={markedDates}
        theme={{
          todayTextColor: '#00BFFF',
          arrowColor: '#10B981',
        }}
        style={styles.calendar}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  title: {
    fontSize: 20,
    fontWeight: '600',
    textAlign: 'center',
    marginVertical: 20,
  },
  calendar: {
    borderWidth: 1,
    borderColor: '#E5E7EB',
    borderRadius: 10,
    margin: 10,
  },
});