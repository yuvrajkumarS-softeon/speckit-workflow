import { useState } from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import SearchBar from './components/SearchBar';
import StatusFilter from './components/StatusFilter';
import OrderList from './components/OrderList';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import { useOrders } from './hooks/useOrders';

// Configure React Query with optimized defaults
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: false, // Don't refetch when window regains focus
      staleTime: 5 * 60 * 1000, // 5 minutes - data fresh for 5 min
      gcTime: 10 * 60 * 1000, // 10 minutes - keep in cache for 10 min
      retry: 2, // Retry failed requests twice with exponential backoff
    },
  },
});

function OrderViewerApp() {
  const [searchUsername, setSearchUsername] = useState('');
  const [hasSearched, setHasSearched] = useState(false);
  const [selectedStatus, setSelectedStatus] = useState('all');

  const { data, isLoading, error, refetch } = useOrders({
    username: searchUsername,
    status: selectedStatus,
    enabled: hasSearched && searchUsername.trim().length > 0,
  });

  const handleSearch = (username: string) => {
    setSearchUsername(username);
    setHasSearched(true);
  };

  const handleStatusChange = (status: string) => {
    setSelectedStatus(status);
  };

  const handleRefresh = () => {
    refetch();
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <h1 className="text-3xl font-bold text-gray-900">
            WMS Order Viewer
          </h1>
        </div>
      </header>
      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <SearchBar onSearch={handleSearch} />

          {hasSearched && (
            <div className="mt-8">
              <div className="flex justify-between items-center mb-6">
                <StatusFilter
                  currentStatus={selectedStatus}
                  onChange={handleStatusChange}
                />
                <button
                  onClick={handleRefresh}
                  className="px-4 py-2 text-sm bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
                >
                  Refresh
                </button>
              </div>

              {isLoading && <LoadingSpinner />}
              
              {error && (
                <ErrorMessage
                  message={
                    error instanceof Error
                      ? error.message
                      : 'An error occurred while fetching orders'
                  }
                />
              )}

              {data && !isLoading && (
                <OrderList orders={data.orders} username={searchUsername} />
              )}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <OrderViewerApp />
    </QueryClientProvider>
  );
}

export default App;
