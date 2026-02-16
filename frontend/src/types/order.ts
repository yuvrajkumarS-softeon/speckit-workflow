/**
 * TypeScript interfaces for Order domain
 */
export interface OrderItem {
  product_name: string;
  quantity: number;
}

export interface Order {
  id: number;
  order_type: string;
  placement_date: string;
  expected_delivery_date: string;
  status: 'pending' | 'shipped' | 'delivered';
  items: OrderItem[];
  handler_name: string | null;
}

export interface OrderListResponse {
  orders: Order[];
  total: number;
  page: number;
  limit: number;
}

export interface ApiError {
  detail: string;
}
