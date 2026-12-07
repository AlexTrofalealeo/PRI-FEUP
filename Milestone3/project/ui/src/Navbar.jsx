import SearchBar from './SearchBar'

export default function Navbar({ onSearch }) {
  return (
    <nav className="bg-white shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <div className="flex-shrink-0">
            <a href="/" className="text-2xl font-bold text-purple-600">
              MovieHub
            </a>
          </div>
          <div className="flex-grow mx-4">
            <SearchBar onSearch={onSearch} />
          </div>
        </div>
      </div>
    </nav>
  )
}

