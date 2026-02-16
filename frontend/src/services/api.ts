/**
 * Axios API client for backend communication
 */
import axios from 'axios';
import type { OrderListResponse } from '../types/order';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export async function getUserOrders(
  username: string,
  status: string = 'all',
  page: number = 1,
  limit: number = 100
): Promise<OrderListResponse> {
  const response = await apiClient.get<OrderListResponse>(
    `/users/${username}/orders`,
    {
      params: { status, page, limit },
    }
  );
  return response.data;
}

export async function healthCheck(): Promise<{ status: string; timestamp: string }> {
  const response = await apiClient.get('/health');
  return response.data;
}

export default apiClient;
