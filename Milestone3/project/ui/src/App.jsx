import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import SearchPage from './SearchPage'
import SearchResults from './SearchResults'

export default function App(){
    return(
        <Router>
            <Routes>
                <Route path="/" element={<SearchPage />} />
                <Route path="/search" element={<SearchResults />} />
            </Routes>
        </Router>
    )
}