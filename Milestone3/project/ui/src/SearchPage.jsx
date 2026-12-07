import { useNavigate } from 'react-router-dom'
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
import { Search } from 'lucide-react'
import { useState } from 'react'

export default function HomePage() {
  const [searchQuery, setSearchQuery] = useState('')
  const navigate = useNavigate()

  const handleSearch = (e) => {
    e.preventDefault()
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery)}`)
    }
  }

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-r from-purple-400 via-pink-500 to-red-500">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-white mb-2">MovieHub</h1>
        <p className="text-xl text-white">Discover your next favorite film</p>
      </div>
      <form onSubmit={handleSearch} className="w-full max-w-md">
        <div className="flex">
          <Input
            type="text"
            placeholder="Search for movies..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="flex-grow rounded-r-none focus-visible:ring-0 focus-visible:ring-offset-0 bg-white"
          />
          <Button type="submit" className="rounded-l-none bg-white hover:bg-gray-100 text-purple-600">
            <Search className="h-4 w-4" />
            <span className="sr-only">Search</span>
          </Button>
        </div>
      </form>
    </div>
  )
}

