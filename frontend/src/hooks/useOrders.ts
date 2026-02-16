import { useQuery } from '@tanstack/react-query';
import { getUserOrders } from '../services/api';
import type { OrderListResponse } from '../types/order';

interface UseOrdersOptions {
  username: string;
  status?: string;
  page?: number;
  limit?: number;
  enabled?: boolean;
}

/**
 * React Query hook for fetching user orders.
 * 
 * Query key structure: ['orders', username, status, page, limit]
 * - Enables automatic cache management per user/filter combination
 * - React Query will refetch when any key parameter changes
 * 
 * Caching strategy:
 * - staleTime: 30s - data considered fresh for 30 seconds
 * - retry: 2 attempts with exponential backoff
 * - enabled: false when username is empty (prevents unnecessary calls)
 */
export function useOrders({
  username,
  status = 'all',
  page = 1,
  limit = 100,
  enabled = true,
}: UseOrdersOptions) {
  return useQuery<OrderListResponse, Error>({
    queryKey: ['orders', username, status, page, limit],
    queryFn: () => getUserOrders(username, status, page, limit),
    enabled: enabled && username.trim().length > 0,
    retry: 2,
    staleTime: 30000, // 30 seconds
  });
}
