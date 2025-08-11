import React, { useState } from 'react';
import {
  View,
  Text,
  Slider,
  TextInput,
  Button,
  Alert,
  StyleSheet,
} from 'react-native';
import axios from 'axios';

export default function MoodEntryScreen() {
  const [mood, setMood] = useState(5);
  const [notes, setNotes] = useState('');
  const token = "ваш-jwt-токен"; // будет из AsyncStorage

  const submit = async () => {
    try {
      await axios.post(
        'http://your-ip:8000/api/mood/',
        {
          mood_score: mood,
          emotion: mood < 3 ? 'sad' : mood < 6 ? 'neutral' : 'happy',
          notes,
          sleep_hours: 7 + (mood - 5) * 0.5, // симуляция
        },
        {
          headers: { Authorization: `Bearer ${token}` },
        }
      );
      Alert.alert('✅ Успешно', 'Ваше настроение сохранено!');
      setNotes('');
    } catch (err) {
      Alert.alert('Ошибка', 'Не удалось сохранить');
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Как вы себя чувствуете?</Text>

      <Slider
        style={styles.slider}
        minimumValue={1}
        maximumValue={10}
        step={1}
        value={mood}
        onValueChange={setMood}
        minimumTrackTintColor="#10B981"
        maximumTrackTintColor="#D1D5DB"
      />

      <Text style={styles.moodText}>{mood} / 10</Text>

      <TextInput
        style={styles.input}
        placeholder="Что повлияло на ваше настроение?"
        value={notes}
        onChangeText={setNotes}
        multiline
      />

      <Button title="Сохранить" onPress={submit} color="#10B981" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: '#fff',
  },
  title: {
    fontSize: 20,
    fontWeight: '600',
    marginBottom: 20,
    textAlign: 'center',
  },
  slider: {
    width: '100%',
    height: 40,
  },
  moodText: {
    fontSize: 18,
    textAlign: 'center',
    marginVertical: 10,
    color: '#333',
  },
  input: {
    borderWidth: 1,
    borderColor: '#ddd',
    borderRadius: 8,
    padding: 10,
    height: 100,
    textAlignVertical: 'top',
    marginBottom: 20,
  },
});