import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000';

export const predictDisease = async (symptoms) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/predict`, {
      symptoms: symptoms
    });
    return response.data;
  } catch (error) {
    console.error('Error predicting disease:', error);
    throw error;
  }
};