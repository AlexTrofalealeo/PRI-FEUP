import { useState, useEffect } from 'react'
import { useSearchParams } from 'react-router-dom'
import Navbar from './Navbar'
import SearchFilters from './SearchFilters'
import { Badge } from "@/components/ui/badge"
import { Star, Popcorn, Users } from 'lucide-react'
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from "@/components/ui/tooltip"
import MovieSkeleton from './MovieSkeleton'


import axios from 'axios';
import { ToastContainer, toast } from 'react-toastify';

export default function SearchPage() {
  const [searchParams, setSearchParams] = useSearchParams(); 
  const [movies, setMovies] = useState([]);  
  const [isLoading, setIsLoading] = useState(false); 
  const [filters, setFilters] = useState({
    order: 'desc',
    sortBy: 'relevance',
  })

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  }

  //Search Movies in Solr's API Call
  const BASE_URL = 'http://localhost:8000';

  async function searchMovies(queryText) {

    setIsLoading(true)
    try {

        const response = await axios.post(`${BASE_URL}/query`, {
            query_text: queryText
        }, {
            headers: {
                'Content-Type': 'application/json'
            }
        });

        const data = response.data;
        const results = data.results;

        return results; 

    } catch (error) {
        if (error.response) {
            toast.error(`Error: ${error.response.data.detail}`);
        } else {
          toast.error(`Error: ${error.message}`);
        }
    } finally {
      setIsLoading(false)
    }

  }

  const handleSearch = (query) => {
    setSearchParams({ q: query })
  }

  useEffect(() => {
    const query = searchParams.get('q')

    if (query) {

      //Everytime the query changes, we remove the old results
      setMovies([]);

      //API Call to SOLR
      async function fetchMovies() {
        const results = await searchMovies(query);
        console.log("Movies", results); 
        setMovies(results);
      }

      fetchMovies();
    }
  }, [searchParams])

  const sortedMovies = [...(movies || [])].sort((a, b) => {
    if (filters.sortBy === 'score') {
      return filters.order === 'asc' ? a.score - b.score : b.score - a.score
    }
    else if (filters.sortBy === 'releaseDate') {
      return filters.order === 'asc' 
        ? new Date(a.release_date).getTime() - new Date(b.release_date).getTime()
        : new Date(b.release_date).getTime() - new Date(a.release_date).getTime()
    }
    else if (filters.sortBy === 'imdb'){
      return filters.order === 'asc' ? a.imdb_score - b.imdb_score : b.imdb_score - a.imdb_score
    }
    else if (filters.sortBy === 'rt'){
      return filters.order === 'asc' ? a.rotten_tomatoes_score - b.rotten_tomatoes_score : b.rotten_tomatoes_score - a.rotten_tomatoes_score
    }
    return 0
  })

  return (
    <div className="min-h-screen bg-gray-100">
      <Navbar onSearch={handleSearch} />
      <div className="max-w-7xl mx-auto mt-8 px-4 sm:px-6 lg:px-8">
        <h2 className="text-2xl font-semibold mb-4">
          Search Results for "{searchParams.get('q')}"
        </h2>
        <div className="flex flex-col md:flex-row gap-8">
          <div className="md:sticky md:top-4 md:max-h-[calc(100vh-2rem)] md:overflow-auto">
              <SearchFilters filters={filters} onFilterChange={setFilters} />
          </div>
          <div className="md:w-3/4">
            {isLoading ? (
              <div className="space-y-6">
                {[1, 2, 3].map((i) => (
                  <MovieSkeleton key={i} />
                ))}
              </div>
            ) : sortedMovies.length > 0 ? (
              <ul className="space-y-6 pb-6">
                {sortedMovies.map((movie) => (
                  <li key={movie.id} className="bg-white p-6 rounded-lg shadow-md">
                    <div className="flex justify-between items-start mb-2">
                      <h3 className="text-xl font-semibold">{movie.title}</h3>
                      <div className="flex items-center gap-4">
                        <TooltipProvider>
                          <Tooltip>
                            <TooltipTrigger>
                              <div className="flex items-center gap-2">
                                <Star className="w-5 h-5 text-yellow-400 fill-yellow-400" />
                                <span className="font-semibold">{movie.imdb_score.toFixed(1)}</span>
                              </div>
                            </TooltipTrigger>
                            <TooltipContent>
                              <p>IMDb Rating</p>
                            </TooltipContent>
                          </Tooltip>
                        </TooltipProvider>
                        
                        <TooltipProvider>
                          <Tooltip>
                            <TooltipTrigger>
                              <div className="flex items-center gap-2">
                                <Popcorn className="w-5 h-5 text-red-500" />
                                <span className="font-semibold">{movie.rotten_tomatoes_score}%</span>
                              </div>
                            </TooltipTrigger>
                            <TooltipContent>
                              <p>Rotten Tomatoes Score</p>
                            </TooltipContent>
                          </Tooltip>
                        </TooltipProvider>
                      </div>
                    </div>
                    
                    <div className="flex flex-wrap gap-2 mb-3">
                      {movie.genres.map((genre) => (
                        <Badge key={genre} variant="secondary">
                          {genre}
                        </Badge>
                      ))}
                    </div>
                    
                    <p className="text-gray-600 mb-4">{movie.overview}</p>
                    
                    <div className="mb-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Users className="w-4 h-4" />
                        <h4 className="font-medium">Cast</h4>
                      </div>
                      <div className="flex flex-wrap gap-2">
                        {movie.cast.map((castMember, index) => (
                          <Badge key={index} variant="outline" className="text-sm">
                            {castMember}
                          </Badge>
                        ))}
                      </div>
                    </div>
                    
                    <div className="flex flex-wrap gap-x-6 gap-y-2 text-sm text-gray-500 border-t pt-4">
                      <div className="flex items-center gap-2">
                        <span className="font-medium">Release Date:</span>
                        {formatDate(movie.release_date)}
                      </div>
                      <div className="flex items-center gap-2">
                        <span className="font-medium">Score:</span>
                        {movie.score.toFixed(2)}
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
            ) : (
              <div className="text-center text-gray-500 bg-white p-8 rounded-lg shadow">
                No movies found for your search.
              </div>
            )}
          </div>
        </div>
      </div>
      <ToastContainer
        position="top-center"
        autoClose={5000}
        hideProgressBar={false}
        newestOnTop={false}
        closeOnClick={false}
        rtl={false}
        pauseOnFocusLoss
        draggable
        pauseOnHover
        theme="light"
      />
    </div>
  )
}