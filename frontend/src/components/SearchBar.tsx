import { useState } from 'react';

interface SearchBarProps {
  onSearch: (username: string) => void;
}

const USERNAME_PATTERN = /^[a-zA-Z0-9._-]+$/;

export default function SearchBar({ onSearch }: SearchBarProps) {
  const [username, setUsername] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const trimmedUsername = username.trim();
    
    if (!trimmedUsername) {
      setError('Please enter a username');
      return;
    }
    
    if (!USERNAME_PATTERN.test(trimmedUsername)) {
      setError('Username can only contain letters, numbers, dots, underscores, and hyphens');
      return;
    }
    
    setError('');
    onSearch(trimmedUsername);
  };

  return (
    <form onSubmit={handleSubmit} className="w-full max-w-2xl mx-auto">
      <div className="flex gap-2">
        <div className="flex-1">
          <input
            type="text"
            value={username}
            onChange={(e) => {
              setUsername(e.target.value);
              setError('');
            }}
            placeholder="Enter username (e.g., john.doe)"
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            aria-label="Username"
          />
          {error && (
            <p className="text-red-600 text-sm mt-1">{error}</p>
          )}
        </div>
        <button
          type="submit"
          disabled={!username.trim()}
          className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed"
        >
          Search
        </button>
      </div>
      <p className="text-sm text-gray-500 mt-2">
        Demo users: john.doe, jane.smith, bob.wilson, alice.chen
      </p>
    </form>
  );
}
