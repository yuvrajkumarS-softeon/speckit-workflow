import React, { useState } from 'react';
import type { Order } from '../types/order';
import { formatDate } from '../utils/dateFormat';

interface OrderCardProps {
  order: Order;
}

function OrderCard({ order }: OrderCardProps) {
  const [showAllProducts, setShowAllProducts] = useState(false);
  const hasManyProducts = order.items.length > 5;
  const displayItems = showAllProducts ? order.items : order.items.slice(0, 5);

  const getStatusBadgeClass = (status: string) => {
    const baseClass = 'px-2 py-1 text-xs font-semibold rounded-full';
    switch (status) {
      case 'pending':
        return `${baseClass} bg-yellow-100 text-yellow-800`;
      case 'shipped':
        return `${baseClass} bg-blue-100 text-blue-800`;
      case 'delivered':
        return `${baseClass} bg-green-100 text-green-800`;
      default:
        return `${baseClass} bg-gray-100 text-gray-800`;
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="text-lg font-semibold text-gray-900">
            Order #{order.id}
          </h3>
          <p className="text-sm text-gray-600">{order.order_type}</p>
        </div>
        <span className={getStatusBadgeClass(order.status)}>
          {order.status.toUpperCase()}
        </span>
      </div>

      <div className="space-y-3">
        <div>
          <h4 className="text-sm font-medium text-gray-700 mb-2">Products:</h4>
          <ul className="space-y-1">
            {displayItems.map((item, index) => (
              <li key={index} className="text-sm text-gray-600">
                {item.product_name}: <span className="font-medium">{item.quantity}</span>
              </li>
            ))}
          </ul>
          {hasManyProducts && (
            <button
              onClick={() => setShowAllProducts(!showAllProducts)}
              className="text-sm text-blue-600 hover:text-blue-700 mt-2 underline"
            >
              {showAllProducts ? 'Show less' : `Show all ${order.items.length} products`}
            </button>
          )}
        </div>

        <div className="grid grid-cols-2 gap-4 pt-3 border-t border-gray-200">
          <div>
            <p className="text-xs text-gray-500">Placement Date</p>
            <p className="text-sm font-medium text-gray-900">
              {formatDate(order.placement_date)}
            </p>
          </div>
          <div>
            <p className="text-xs text-gray-500">Expected Delivery</p>
            <p className="text-sm font-medium text-gray-900">
              {formatDate(order.expected_delivery_date)}
            </p>
          </div>
        </div>

        <div className="pt-3 border-t border-gray-200">
          <p className="text-xs text-gray-500">Handler</p>
          <p className="text-sm font-medium text-gray-900">
            {order.handler_name || 'Not assigned'}
          </p>
        </div>
      </div>
    </div>
  );
}

export default React.memo(OrderCard);
